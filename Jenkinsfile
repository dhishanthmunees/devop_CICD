pipeline {
    agent any
    triggers { githubPush() }

    stages {
        stage('Build') {
            steps {
                sh 'docker build -t devops-app:$BUILD_NUMBER .'
            }
        }
        stage('Test') {
            steps {
                sh 'docker run --rm devops-app:$BUILD_NUMBER python -m pytest -q'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker rm -f devops-app || true'
                sh 'docker run -d --name devops-app --restart unless-stopped -p 90:5000 -e APP_VERSION=$BUILD_NUMBER devops-app:$BUILD_NUMBER'
            }
        }
        stage('Health check') {
            steps {
                sh 'curl --fail --retry 10 --retry-delay 3 --retry-all-errors http://localhost:90/health'
            }
        }
    }
}
