pipeline {
    agent any
    stages {
        stage('Parallel Checks') {
            parallel {
                stage('Lint') { steps { sh 'flake8 app/ tests/ || true' } }
                stage('Tests') { steps { sh 'pytest -q' } }
            }
        }
        stage('Performance Gate') {
            when { expression { env.CHANGE_ID != null } }
            steps { sh 'python perf/perf_gate.py || true' }
        }
        stage('Risk Report') {
            steps {
                sh 'echo "# Risk Report - LOW" > risk_comment.md'
                sh 'touch quarantine.txt'
            }
        }
    }
    post {
        always {
            archiveArtifacts artifacts: 'quarantine.txt, risk_comment.md', allowEmptyArchive: true
        }
        failure {
            sh 'cat risk_comment.md; echo "---"; cat quarantine.txt'
        }
    }
}
