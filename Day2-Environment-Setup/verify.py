import platform
import shutil
import sys


print("Python:", sys.version)
print("OS:", platform.system())
print("Architecture:", platform.machine())

for tool in ("git", "pip", "jupyter", "code"):
    location = shutil.which(tool)
    print(tool, location or "Not found on PATH")

print("Arithmetic:", 10 + 20, 10 * 20)
