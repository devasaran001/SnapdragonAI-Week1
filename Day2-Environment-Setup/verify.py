import sys, platform, shutil
print("Python:", sys.version)
print("OS:", platform.system())
print("Architecture:", platform.machine())
for tool in ("git", "pip", "jupyter", "code"):
    print(tool, shutil.which(tool) or "Not found on PATH")
print("Arithmetic:", 10 + 20, 10 * 20)
