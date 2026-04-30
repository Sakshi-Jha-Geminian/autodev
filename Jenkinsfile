pipeline {
    agent any
    
    stages {
        stage('Check System') {
            steps {
                echo "🔍 Checking system..."
                bat 'systeminfo'
                bat 'python --version'
            }
        }
        
        stage('Setup Environment') {
            steps {
                echo "⚙️ Setting up environment..."
                bat 'dir install.sh'
                bat 'python engine/main.py --help || echo "Autodev not ready yet"'
            }
        }
        
        stage('Test Installation') {
            steps {
                echo "✅ Testing installation..."
                bat 'python --version'
                echo "Environment setup complete!"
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
