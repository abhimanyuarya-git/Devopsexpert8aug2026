pipeline {
    agent { label 'agent1' }

    environment {
        APP_NAME = 'jenkins-pipeline-test'
        APP_PORT = '3000'
    }

    stages {
        stage('Checkout') {
            steps { checkout scm }          // requires "Pipeline script from SCM"
        }

        stage('Setup Node.js') {
            steps { sh 'node --version; npm --version' }
        }

        stage('Install Dependencies') {
            steps { sh 'npm ci || npm install' }
        }

        stage('Lint Code') {
            steps { sh 'npm run lint || true' }
        }

        stage('Run Tests') {
            steps { sh 'npm test' }
        }

        stage('Build') {
            steps {
                sh '''
                    echo "Build timestamp: $(date)"      >  build-info.txt
                    echo "Build number: ${BUILD_NUMBER}" >> build-info.txt
                    echo "Git commit: ${GIT_COMMIT}"     >> build-info.txt
                    cat build-info.txt
                '''
            }
        }

        stage('Deploy to Staging') {
            steps {
                sh '''
                    JENKINS_NODE_COOKIE=dontKillMe nohup npm start > app.log 2>&1 &
                    sleep 5
                '''
            }
        }

        stage('Health Check') {
            steps {
                sh 'curl -fsS http://localhost:${APP_PORT}/health'
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: 'build-info.txt', fingerprint: true
            echo 'Pipeline succeeded'
        }
        failure { echo 'Pipeline failed' }
        cleanup { cleanWs() }
    }
}