pipeline {
    agent any

    environment {
        COMPOSE_PROJECT_NAME = 'devops-assignment-3'
    }

    stages {

        stage('1. Checkout and Code Linting') {
            steps {
                checkout scm

                sh '''
                    docker run --rm \
                    -v "$WORKSPACE/app:/src" \
                    -w /src python:3.11-slim \
                    python -m py_compile app.py

                    docker run --rm \
                    -v "$WORKSPACE/selenium-tests:/src" \
                    -w /src python:3.11-slim \
                    python -m py_compile test_books.py
                '''
            }
        }

        stage('2. Dependency and Build Validation') {
            steps {
                sh '''
                    docker compose config -q
                    docker compose build web tests
                '''
            }
        }

        stage('3. Docker Deployment') {
            steps {
                sh '''
                    docker compose up -d db web selenium

                    for i in $(seq 1 30); do
                        if curl -fsS http://localhost:5000/health; then
                            echo "Flask application is healthy."
                            break
                        fi
                        echo "Waiting for Flask application..."
                        sleep 2
                    done

                    curl -fsS http://localhost:5000/health
                '''
            }
        }

        stage('4. Selenium Automated Testing') {
            steps {
                sh '''
                    mkdir -p reports
                    docker compose run --rm tests
                '''
            }
            post {
                always {
                    junit 'reports/report.xml'
                    archiveArtifacts artifacts: 'reports/report.xml',
                                     allowEmptyArchive: false
                }
            }
        }

        stage('5. Email Notification') {
            steps {
                echo 'Pipeline completed. Email notification configuration will be added after SMTP setup.'
            }
        }
    }

    post {
        success {
            echo 'All pipeline stages completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Please check the Jenkins Console Output.'
        }
    }
}
