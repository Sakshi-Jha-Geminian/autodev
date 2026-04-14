import subprocess

def check_command(cmd):
    result = subprocess.run(f"which {cmd}", shell=True, capture_output=True, text=True)
    return result.returncode == 0


def fix_git(manager):
    print("🔍 Checking Git installation...")

    if check_command("git"):
        print("✅ Git is already installed and working")
    else:
        print("❌ Git is not installed or broken")
        print("👉 Installing Git now...")

        if manager == "apt":
            subprocess.run("sudo apt install -y git", shell=True)
        elif manager == "dnf":
            subprocess.run("sudo dnf install -y git", shell=True)

        print("✅ Git should now be fixed")
