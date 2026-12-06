// Jenkins pipeline for Jenkins_demo
// CI: test + build images.  CD: deploy, health check, rollback, cleanup.

pipeline {
    // Run on the Jenkins machine (our VM)
    agent any

    options {
        timestamps()                                      // show time on each log line
        disableConcurrentBuilds()                         // one build at a time (small VM)
        buildDiscarder(logRotator(numToKeepStr: '10'))    // keep only the last 10 builds
    }

    environment {
        // Used by docker-compose.yml to tag images, e.g. jenkins-demo-backend:5
        TAG = "${BUILD_NUMBER}"
        // File where we save the last version that passed the health check
        LAST_GOOD_FILE = "${JENKINS_HOME}/jenkins_demo_last_good_tag"
        HEALTH_URL = 'http://localhost/api/health'
    }

    stages {
        stage('Checkout') {
            steps {
                // Get the code from GitHub (the repo set in the job config)
                checkout scm
                sh 'git log --oneline -1'
            }
        }

        stage('Backend tests') {
            // Run this stage inside a Python container (Docker Pipeline plugin)
            agent {
                docker {
                    image 'python:3.12-slim'
                    args '-e HOME=/tmp'   // give pip a writable home folder
                    reuseNode true        // use the same workspace (same code)
                }
            }
            steps {
                dir('Backend') {
                    sh '''
                        python -m venv .venv
                        .venv/bin/pip install --no-cache-dir -q -r requirements-dev.txt
                        .venv/bin/pytest -v
                    '''
                }
            }
        }

        stage('Frontend lint + build') {
            // Run this stage inside a Node container
            agent {
                docker {
                    image 'node:22-alpine'
                    args '-e HOME=/tmp'   // give npm a writable home folder
                    reuseNode true
                }
            }
            steps {
                dir('Frontend') {
                    sh '''
                        npm ci --no-audit --no-fund
                        npm run lint
                        npm run build
                    '''
                }
            }
        }

        stage('Build images') {
            steps {
                // Builds both images with the tag = build number
                sh 'docker compose build'
                sh 'docker images | grep jenkins-demo'
            }
        }

        // ---------------- CD ----------------

        stage('Deploy') {
            steps {
                script { env.DEPLOY_STARTED = 'true' }   // so rollback knows deploy began
                sh '''
                    echo "Last good version: $(cat "$LAST_GOOD_FILE" 2>/dev/null || echo latest)"
                    echo "Deploying version: $TAG"
                    # --no-build: use the images we built above (tag = $TAG)
                    docker compose up -d --no-build
                    docker compose ps
                '''
            }
        }

        stage('Health check') {
            steps {
                sh '''
                    # Try 10 times, 3 seconds apart (about 30 seconds)
                    for i in $(seq 1 10); do
                        if curl -fsS "$HEALTH_URL"; then
                            echo ""
                            echo "Healthy on try $i"
                            exit 0
                        fi
                        echo "Not healthy yet (try $i), waiting..."
                        sleep 3
                    done
                    echo "Health check FAILED"
                    exit 1
                '''
                // Healthy: remember this version as the new "last good"
                sh 'echo "$TAG" > "$LAST_GOOD_FILE"'
            }
        }

        stage('Cleanup old images') {
            steps {
                sh '''
                    # Keep the newest 3 numbered tags of each image, delete older ones
                    for repo in jenkins-demo-backend jenkins-demo-frontend; do
                        docker images "$repo" --format '{{.Tag}}' \
                          | grep -E '^[0-9]+$' | sort -rn | tail -n +4 \
                          | xargs -r -I{} docker rmi "$repo:{}" || true
                    done
                    # Delete unused image layers
                    docker image prune -f
                '''
            }
        }
    }

    post {
        success {
            echo "Deployed version ${TAG}. App: http://13.211.124.163"
        }
        failure {
            script {
                if (env.DEPLOY_STARTED == 'true') {
                    // Deploy began but failed: go back to the last good version
                    sh '''
                        GOOD=$(cat "$LAST_GOOD_FILE" 2>/dev/null || echo latest)
                        echo "ROLLBACK to version: $GOOD"
                        TAG="$GOOD" docker compose up -d --no-build
                        docker compose ps
                    '''
                } else {
                    echo 'CI failed before deploy. Live app was not changed.'
                }
            }
        }
    }
}
