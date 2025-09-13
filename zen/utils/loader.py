#
# <! loader.py !>
#

import importlib.util, pathlib, sys

class pluginLoader:
    def __init__(self, api, plData):
        self.api = api
        self.plData = plData
        self.plugins = {}

    def load_plugins(self):
        for file in pathlib.Path("assets/plugins").glob("*.py"):
            name = file.stem
            module = self._load_module(name, file)
            if module:
                self.plugins[name] = module

    def _load_module(self, name: str, path: pathlib.Path):
        spec = importlib.util.spec_from_file_location(name, path)
        if not spec or not spec.loader:
            return None
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        module.api = self.api
        module.a = self.api
        module.pldata = self.plData
        module.pld = self.plData
        try:
            spec.loader.exec_module(module)
            return module
        except Exception as e:
            return None
