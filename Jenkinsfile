
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out source code from GitHub'
                checkout scm
            }
        }

        stage('Python Version') {
            steps {
                bat '"C:\\Users\\shrik\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe" --version'
            }
        }

        stage('Create Virtual Environment') {
            steps {
                bat '"C:\\Users\\shrik\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe" -m venv jenkins-venv'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'jenkins-venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Run Matrix Tests') {
            matrix {
                axes {
                    axis {
                        name 'TEST_SUITE'
                        values 'inventory', 'validation'
                    }
                }

                stages {
                    stage('Execute Tests') {
                        steps {
                            bat 'if not exist reports mkdir reports'

                            bat 'jenkins-venv\\Scripts\\python.exe -m pytest tests/test_%TEST_SUITE%.py -v --junitxml=reports\\%TEST_SUITE%-results.xml'
                        }
                    }
                }
            }
        }
    }

    post {
        always {
            junit 'reports/*.xml'

            archiveArtifacts artifacts: 'reports/*.xml',
                             fingerprint: true
        }

        success {
            echo 'All matrix tests passed successfully!'
        }

        failure {
            echo 'Matrix pipeline failed. Check the console output.'
        }
    }
}
