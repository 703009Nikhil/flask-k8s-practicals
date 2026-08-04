pipeline {
    agent any

    environment {
        KUBECONFIG = "C:\\ProgramData\\Jenkins\\.jenkins\\.kube\\config"
        DOCKER_IMAGE = "nickjons/flask-app"
        DOCKER_TAG = "v14"
    }

    stages {
        stage('Deploy') {
            steps {
                echo '🚀 Deploying existing Docker image to Kubernetes...'
                sh 'kubectl set image deployment/flask-deployment flask-container=$DOCKER_IMAGE:$DOCKER_TAG --record'
                sh 'kubectl apply -f flask-service.yaml'
            }
        }
    }

    post {
        success {
            echo '✅ Deployment successful!'
        }
        failure {
            echo '❌ Deployment failed. Check logs.'
        }
    }
}
