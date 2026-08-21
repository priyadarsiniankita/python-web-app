pipeline {
    agent any

    environment {
        IMAGE = "discoverdevops/python-web-app"
        DEPLOYMENT = "python-web-app"
    }

    stages {

        stage('Checkout') {
            steps {
                echo "Code pulled from GitHub by Jenkins. Files:"
                sh 'ls -la && ls -la k8s'
            }
        }

        stage('Build Image') {
            steps {
                sh 'docker build -t $IMAGE:$BUILD_NUMBER .'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DH_USER',
                    passwordVariable: 'DH_PASS'
                )]) {
                    sh '''
                        docker login -u $DH_USER -p $DH_PASS
                        docker push $IMAGE:$BUILD_NUMBER
                    '''
                }
            }
        }

        stage('Deploy to Minikube') {
            steps {
                sh '''
                    sed "s|__IMAGE_TAG__|$BUILD_NUMBER|g" k8s/deployment.yaml > deployment.rendered.yaml
                    kubectl apply -f deployment.rendered.yaml
                    kubectl apply -f k8s/service.yaml
                    kubectl rollout status deployment/$DEPLOYMENT --timeout=120s
                '''
            }
        }

        stage('Verify') {
            steps {
                sh 'kubectl get pods -o wide && kubectl get svc python-web-app'
            }
        }
    }
}