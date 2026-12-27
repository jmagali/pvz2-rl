import importlib.util
from pathlib import Path
def check(ok,Lawn,levels):
    spec=importlib.util.spec_from_file_location('sandstorm',Path(__file__).parent/'sandstorm.py'); same=importlib.util.module_from_spec(spec); spec.loader.exec_module(same)
    same.check(ok,Lawn,levels,'frostbite_caves','snowstorm')
