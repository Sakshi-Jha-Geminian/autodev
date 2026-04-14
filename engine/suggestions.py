import subprocess

def ask_user(question):
    choice = input(f"{question} (y/n): ").lower()
    return choice == "y"


def suggest_for_package(pkg, run_command, preview):
    suggestions = {
        "node": [
            {"name": "npm", "install": "sudo apt install -y npm"},
            {"name": "nvm", "install": "curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.5/install.sh | bash", "post": "source ~./bashrc"}
        ],
        "git": [
            {"name": "gh", "install": "sudo apt install -y gh"}
        ],
        "python": [
            {"name": "pip", "install": "sudo apt install -y python3-pip"},
            {"name": "virtualenv", "install": "pip install virtualenv"}
        ]
    }

    if pkg not in suggestions:
        return

    print("\n💡 You may also want:")

    for tool in suggestions[pkg]:
        print(f"   → {tool['name']}")

    choice = input("\n👉 Install suggested tools? (y/n): ").lower()

    if choice != "y":
        return

    for tool in suggestions[pkg]:
        print(f"\n📦 Installing {tool['name']}...")
        run_command(tool["install"], preview)

    if "post" in tool:
        print("⚠️ Run this to finish setup:")
        print(f"👉 {tool['post']}")
