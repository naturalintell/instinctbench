"""One file per sector. A sector file declares its areas, its sources (with their licences) and its families, and nothing else in the
repository has to change when a sector is added. docs/SECTOR_GUIDE.md has the rules and a worked example."""
import importlib, pkgutil
for _m in sorted(m.name for m in pkgutil.iter_modules(__path__)): importlib.import_module(__name__ + "." + _m)
