pipeline {
    agent any

    environment {
        IMAGE_NAME     = "python-web-app"
        CONTAINER_NAME = "python-web-app"
        HOST_PORT      = "5000"
        APP_PORT       = "5000"
    }

    stages {

        stage('Checkout') {
            steps {
                echo "Jenkins has already pulled the code from GitHub. Verifying files:"
                sh 'ls -la'
            }
        }

        stage('Build Image') {
            steps {
                echo "Building Docker image tagged with build number ${BUILD_NUMBER}"
                sh "docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} ."
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f $CONTAINER_NAME || true

                    docker run -d \
                        --name $CONTAINER_NAME \
                        -e APP_VERSION=$BUILD_NUMBER \
                        -p $HOST_PORT:$APP_PORT \
                        $IMAGE_NAME:$BUILD_NUMBER
                '''
            }
        }

        stage('Verify') {
            steps {
                echo "Giving the container a moment to boot, then checking it responds"
                sh "sleep 5 && curl -s http://localhost:5000/health"
            }
        }
    }

    post {
        success {
            echo "Deployed. Open http://<EC2_PUBLIC_IP>:5000 in your browser."
        }

        failure {
            echo "Pipeline failed. Read the stage logs above to find the failing step."
        }
    }
}