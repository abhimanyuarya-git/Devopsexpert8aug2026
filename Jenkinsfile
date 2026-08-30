pipeline {
    agent { label 'agent1' }

    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
        timeout(time: 20, unit: 'MINUTES')
    }

    environment {
        APP_DIR  = '.'          // change to your subfolder if needed
        APP_PORT = '3000'       // must match what your app listens on
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'git log -1 --oneline; ls -la'
            }
        }

        stage('Setup') {
            steps { sh 'node --version; npm --version' }
        }

        stage('Install') {
            steps {
                dir("${APP_DIR}") {
                    sh 'npm ci || npm install'
                }
            }
        }

        stage('Lint') {
            steps {
                dir("${APP_DIR}") { sh 'npm run lint --if-present' }
            }
        }

        stage('Test') {
            steps {
                dir("${APP_DIR}") { sh 'npm test --if-present' }
            }
        }

        stage('Build Info') {
            steps {
                dir("${APP_DIR}") {
                    sh '''
                        {
                          echo "Build:  ${BUILD_NUMBER}"
                          echo "Commit: ${GIT_COMMIT}"
                          echo "Date:   $(date)"
                        } > build-info.txt
                        cat build-info.txt
                    '''
                }
            }
        }

        stage('Deploy to Staging') {
            steps {
                dir("${APP_DIR}") {
                    sh '''
                        sudo /usr/bin/systemctl stop demo-app || true

                        rm -rf /home/jenkins/app
                        mkdir -p /home/jenkins/app
                        cp -r ./* /home/jenkins/app/

                        sudo /usr/bin/systemctl restart demo-app
                        sleep 3

                        systemctl --no-pager --full status demo-app || true
                        systemctl is-active demo-app
                    '''
                }
            }
        }

        stage('Health Check') {
            steps {
                sh 'curl -fsS http://localhost:${APP_PORT}/health || curl -fsS http://localhost:${APP_PORT}/'
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: "${APP_DIR}/build-info.txt", fingerprint: true, allowEmptyArchive: true
            echo 'Pipeline succeeded'
        }
        failure { echo 'Pipeline failed — check the stage above' }
        cleanup { cleanWs() }
    }
}