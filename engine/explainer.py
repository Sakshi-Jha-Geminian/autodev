def explain_action(intent):
    if intent["action"] == "install":
        print(f"📦 I will install {intent['package']} and its dependencies.")

    elif intent["action"] == "setup":
        print(f"⚙️ I will setup a {intent['target']} environment.")

    elif intent["action"] == "setup_project":
        print("🔍 I will detect project type and set up environment automatically.")

    elif intent["action"] == "fix":
        print(f"🛠️ I will try to fix {intent['target']}.")
