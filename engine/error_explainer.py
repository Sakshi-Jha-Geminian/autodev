def explain_error(error_msg):
    error_msg = error_msg.lower()

    if "unable to locate package" in error_msg:
        return "❌ Package not found. It may not exist in apt. Trying fallback..."

    if "permission denied" in error_msg:
        return "❌ Permission issue. Try using sudo."

    if "not found" in error_msg:
        return "❌ Command not found. It may not be installed."

    return f"❌ Error: {error_msg}"
