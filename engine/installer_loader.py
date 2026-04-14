import importlib

def get_installer(pkg):
    try:
        module = importlib.import_module(f"installers.{pkg}")
        return module.install
    except:
        return None
