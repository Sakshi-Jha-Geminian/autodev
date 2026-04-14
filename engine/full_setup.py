def setup_full(target, install_package, detect_package_manager, preview=False):
    manager = detect_package_manager()

    if target == "web":
        tools = ["git", "nodejs", "npm", "docker.io", "code"]

    elif target == "python":
        tools = ["python3", "python3-pip", "python3-venv", "jupyter"]

    elif target == "devops":
        tools = ["git", "docker.io", "kubectl", "terraform"]

    else:
        print("❌ Unknown setup type")
        return

    print(f"🚀 Setting up {target} environment...")

    for tool in tools:
        print(f"\n📦 Installing {tool}...")
        install_package(tool, manager, preview)

    print("\n✅ Setup complete!")
