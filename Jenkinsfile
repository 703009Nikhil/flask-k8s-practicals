pipeline {
    agent any

    stages {
        stage('Deploy') {
            steps {
                echo 'Deploying existing Docker image to Kubernetes...'
                sh 'kubectl set image deployment/flask-deployment flask-container=nickjons/flask-app:v14 --record'
                sh 'kubectl apply -f flask-service.yaml'
            }
        }
    }
}
