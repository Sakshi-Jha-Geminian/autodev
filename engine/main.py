import os
import sys
import subprocess

if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from installer_loader import get_installer
from setup_handler import setup_python
from package_map import get_package_name
from suggestions import suggest_for_package
from fixer import fix_git
from project_detector import detect_project_type
from explainer import explain_action 
from undo import undo_last
from full_setup import setup_full
from error_explainer import explain_error

def detect_package_manager():
    try:
        with open("/etc/os-release") as f:
            data = f.read().lower()

        if "ubuntu" in data or "debian" in data:
            return "apt"
        elif "rhel" in data or "centos" in data:
            return "dnf"
    except:
        pass

    return "unknown"


def parse_input(user_input):
    words = user_input.lower().split()

    # 🔥 FIRST check specific case
    if "setup" in words and "project" in words:
        return {"action": "setup_project"}

    if "setup" in words and "web" in words:
        return {"action": "setup_full", "target": "web"}

    if "setup" in words and "python" in words:
        return {"action":  "setup_full", "target": "python"}

    if "setup" in words and "devops" in words:
        return {"action":  "setup_full", "target": "devops"}

    # Then general cases
    if "install" in words:
        return {"action": "install", "package": words[-1]}

    if "setup" in words:
        return {"action": "setup", "target": words[-1]}

    if "fix" in words:
        return {"action": "fix", "target": words[-1]}

    if "undo" in words:
        return {"action": "undo"}

    return {"action": "unknown"}


def run_command(cmd, preview=False):
    if preview:
        print(f"[PREVIEW] {cmd}")
        return True

    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(f" Error:\n{result.stderr}")

        try:
            from error_explainer import explain_error
            print(explain_error(result.stderr))
        except:
            print("⚠️ Could not explain error")

        return False

    # Save history only if real execution
    import os

    if not preview:
        os.makedirs("utils", exist_ok=True)

        with open("utils/history.log", "a") as f:
            f.write(cmd + "\n")

    return True


def install_package(pkg, manager, preview):
    pkg_name = get_package_name(pkg, manager)

    print(f"⚙️ Trying to install {pkg_name} using {manager}...")

    if manager == "apt":
        cmd = f"sudo apt update && sudo apt install -y {pkg_name}"
    elif manager == "dnf":
        cmd = f"sudo dnf install -y {pkg_name}"
    else:
        print(" Unsupported OS")
        return

    if run_command(cmd, preview):
        print(" Installed via package manager")
        return

    print("⚠️ Primary install failed. Trying fallback...")

    # SNAP
    print(" Trying snap...")
    if run_command(f"sudo snap install {pkg_name}", preview):
        print(" Installed via snap")
        return

    print(" Retrying snap with --classic...")
    if run_command(f"sudo snap install {pkg_name} --classic", preview):
        print(" Installed via snap (classic)")
        return

    # FLATPAK
    print(" Trying flatpak...")
    run_command("sudo apt install -y flatpak", preview)

    if run_command(f"flatpak install -y flathub {pkg_name}"):
        print(" Installed via flatpak")
        return

    print(" Failed to install package using all methods")


def main():
    print(" DEBUG: main() started")

    if len(sys.argv) < 2:
        print('Usage: autodev "install <package>"')
        return

    user_input = sys.argv[1]
    preview = "--preview" in sys.argv

    intent = parse_input(user_input)
    manager = detect_package_manager()
    
    if intent["action"] == "undo":
        undo_last()
        return

    # 🔥 Explain before action
    explain_action(intent)

    confirm = input(" Proceed? (y/n): ").lower()
    if confirm != "y":
        print(" Operation cancelled")
        return

    if intent["action"] == "install":
        pkg = intent["package"]

        installer = get_installer(pkg)

        if installer:
            print(f" Using custom installer for {pkg}")
            installer(manager, preview)
            suggest_for_package(pkg, run_command, preview)
        else:
            install_package(pkg, manager, preview)
            suggest_for_package(pkg, run_command, preview)

    elif intent["action"] == "setup_project":
        project_type = detect_project_type()


        print(f" Detected project type: {project_type}")

        if project_type == "python":
            setup_python(manager)

        elif project_type == "node":
            print(" Setting up Node Project...")
            install_package("node", manager, preview)
        
        else:
            print(" Could not detect project type")

    elif intent["action"] == "fix":
        target = intent["target"]

        if target == "git":
            fix_git(manager)
        else:
            print(" Fix not supported for this tool")


    elif intent["action"] == "setup_full":
        setup_full(
            intent["target"], 
            install_package, 
            detect_package_manager, 
            preview
        )
    else:
        print(" Command not understood")


if __name__ == "__main__":
    main()
