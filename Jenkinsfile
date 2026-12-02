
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

        stage('Run Tests in Parallel') {
            steps {
                bat 'if not exist reports mkdir reports'

                script {
                    parallel(
                        'Inventory Tests': {
                            bat 'jenkins-venv\\Scripts\\python.exe -m pytest tests/test_inventory.py -v --junitxml=reports\\inventory-results.xml'
                        },
                        'Validation Tests': {
                            bat 'jenkins-venv\\Scripts\\python.exe -m pytest tests/test_validation.py -v --junitxml=reports\\validation-results.xml'
                        }
                    )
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
            echo 'All parallel tests passed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}
