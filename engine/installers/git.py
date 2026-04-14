import subprocess
from main import run_command

def install(manager, preview=False):
    print("🔧 Custom Git Installer Running...")

    if manager == "apt":
        cmd = "sudo apt update && sudo apt install -y git"
    elif manager == "dnf":
        cmd = "sudo dnf install -y git"
    else:
        print("Unsupported OS")
        return

    run_command(cmd, preview)

    print("✅ Git installation complete")
