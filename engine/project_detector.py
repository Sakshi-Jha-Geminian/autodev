import os

def detect_project_type():
    files = os.listdir()

    if "requirements.txt" in files:
        return "python"

    if "package.json" in files:
        return "node"

    return "unknown"
