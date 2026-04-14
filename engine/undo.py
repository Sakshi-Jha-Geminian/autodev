import os

def undo_last():
    history_file = "utils/history.log"

    if not os.path.exists(history_file):
        print("❌ No history found")
        return

    with open(history_file, "r") as f:
        lines = f.readlines()

    if not lines:
        print("❌ Nothing to undo")
        return

    last_cmd = lines[-1].strip()

    print(f"🔄 Undoing: {last_cmd}")

    # 🔥 Better parsing
    parts = last_cmd.split()

    if "install" in parts:
        pkg = parts[-1]

        if "apt" in parts:
            undo_cmd = f"sudo apt remove -y {pkg}"
        elif "dnf" in parts:
            undo_cmd = f"sudo dnf remove -y {pkg}"
        else:
            print("❌ Unknown package manager")
            return

    else:
        print("❌ Cannot undo this command")
        return

    os.system(undo_cmd)

    # remove last line
    with open(history_file, "w") as f:
        f.writelines(lines[:-1])

    print("✅ Undo completed")
