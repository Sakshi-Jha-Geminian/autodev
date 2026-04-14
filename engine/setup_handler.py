import subprocess

def setup_python(manager):
    print("🐍 Setting up Python environment...")

    # Install python + pip
    if manager == "apt":
        subprocess.run("sudo apt install -y python3 python3-pip python3-venv", shell=True)
    elif manager == "dnf":
        subprocess.run("sudo dnf install -y python3 python3-pip", shell=True)

    # Create virtual environment
    subprocess.run("python3 -m venv venv", shell=True)

    print("✅ Virtual environment created (venv folder)")
    print("👉 Activate using: source venv/bin/activate")
