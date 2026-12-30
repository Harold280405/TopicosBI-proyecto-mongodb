pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    environment {
        PYTHON_EXE = 'C:\\Users\\ROBERT-SS\\AppData\\Local\\Programs\\Python\\Python315\\python.exe'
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
                bat '"%PYTHON_EXE%" --version'
                bat '"%PYTHON_EXE%" -m venv myenv'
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