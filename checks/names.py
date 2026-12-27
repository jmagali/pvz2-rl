# Finds names that are used but don't exist, such as a function that was moved to another file
import sys; sys.path.insert(0,'.')
import ast,builtins,importlib,symtable
from pathlib import Path
def unknown(path):
    source=path.read_text(encoding='utf-8'); table=symtable.symtable(source,str(path),'exec')
    module=importlib.import_module('.'.join(path.with_suffix('').parts)); known=set(dir(module))|set(table.get_identifiers())|set(dir(builtins)); bad=set()
    def look(scope):
        for child in scope.get_children():
            bad.update(symbol.get_name() for symbol in child.get_symbols() if symbol.is_global() and symbol.get_name() not in known)
            look(child)
    look(table)
    # Things taken from another of our modules, such as renderer.WHITE
    for node in ast.walk(ast.parse(source)):
        if isinstance(node,ast.Attribute) and isinstance(node.value,ast.Name):
            other=getattr(module,node.value.id,None)
            if type(other).__name__=='module' and getattr(other,'__file__',None) and Path.cwd() in Path(other.__file__).parents and 'venv' not in other.__file__ and not hasattr(other,node.attr): bad.add(f'{node.value.id}.{node.attr}')
    return bad
paths=[Path(name) for name in ('ppo.py','train.py','charts.py')]+[path for folder in ('simulation','display','learning') for path in sorted(Path(folder).rglob('*.py')) if path.name!='__init__.py']
found={str(path):names for path in paths if (names:=unknown(path))}
for path,names in found.items(): print('FAIL',path,'uses unknown names:',', '.join(sorted(names)))
if not found: print('ok   every name exists in',len(paths),'files')
