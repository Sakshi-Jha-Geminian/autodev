PACKAGE_MAP = {
    "git": {
        "default": "git"
    },
    "python": {
        "apt": "python3",
        "dnf": "python3"
    },
    "pip": {
        "default": "python3-pip"
    },
    "node": {
        "apt": "nodejs",
        "dnf": "nodejs"
    }
}


def get_package_name(pkg, manager):
    pkg = pkg.lower()

    if pkg in PACKAGE_MAP:
        mapping = PACKAGE_MAP[pkg]
        return mapping.get(manager, mapping.get("default", pkg))

    return pkg
