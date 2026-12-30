pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    environment {
        MONGODB_URI = 'mongodb://localhost:27017'
        MONGODB_NAME = 'biblioteca27'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install') {
            steps {
                bat 'python --version'
                bat 'python -m venv myenv'
                bat 'myenv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Run tests') {
            steps {
                bat 'myenv\\Scripts\\python.exe -m compileall -q notebook'
                bat 'myenv\\Scripts\\python.exe notebook/connect.py'
            }
        }
    }

    post {
        success {
            echo 'Pipeline ejecutado correctamente.'
        }

        failure {
            echo 'Error durante la ejecucion del pipeline.'
        }
    }
}