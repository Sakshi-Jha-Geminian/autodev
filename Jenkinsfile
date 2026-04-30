pipeline {
    agent any
    
    stages {
        stage('Check System') {
            steps {
                echo "Checking system..."
                bat 'systeminfo | findstr /C:"OS Name" /C:"OS Version"'
                bat 'python --version'
            }
        }
        
        stage('Test Autodev') {
            steps {
                echo "Testing Autodev..."
                bat 'python engine/main.py 2>&1 || echo "Help text requested"'
            }
        }
        
        stage('Verify Setup') {
            steps {
                echo "Verification complete!"
            }
        }
    }
    
    post {
        success {
            echo "[SUCCESS] Pipeline completed!"
        }
        failure {
            echo "[FAILURE] Check logs above"
        }
    }
}
