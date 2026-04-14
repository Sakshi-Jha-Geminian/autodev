def get_package_name(pkg, manager):
    mapping = {
        "code": {
            "apt": None,
            "snap": "code",
        },
        "docker": {
            "apt": "docker.io",
        },
        "node": {
            "apt": "nodejs",
        }
    }

    if pkg in mapping:
        return mapping[pkg].get(manager, pkg)

    return pkg
