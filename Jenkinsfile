pipeline {
    agent any

    stages {
        stage('Checks') {
            parallel {
                stage('Pytest') {
                    steps {
                        sh 'pytest -q'
                    }
                }
                stage('Pip Audit') {
                    steps {
                        sh 'pip-audit -r requirements.txt'
                    }
                }
            }
        }
    }
}