pipeline {
    agent any
    
    stages {
        stage('Check System') {
            steps {
                echo "🔍 Checking system..."
                sh 'uname -a'
                sh 'which python3'
            }
        }
        
        stage('Setup Environment') {
            steps {
                echo "⚙️ Setting up environment..."
                sh 'chmod +x install.sh'
                sh './install.sh'
            }
        }
        
        stage('Test Installation') {
            steps {
                echo "✅ Testing installation..."
                sh 'which autodev'
                sh 'autodev --help || echo "Autodev not in PATH yet"'
            }
        }
    }
    
    post {
        success {
            echo "🎉 Pipeline completed successfully!"
        }
        failure {
            echo "❌ Pipeline failed. Check logs above."
        }
    }
}
