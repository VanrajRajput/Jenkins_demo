// Jenkins pipeline for Jenkins_demo
// Step 1: CI only (test + build). Deploy stages come later.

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
    }

    post {
        success {
            echo "CI passed. Images tagged: ${TAG}"
        }
        failure {
            echo 'CI failed. Check the red stage above.'
        }
    }
}
