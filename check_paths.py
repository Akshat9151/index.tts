import os
import sys

print("Python executable:", sys.executable)
print("\nPython version:", sys.version)
print("\nPython path:", "\n".join(sys.path))

import site
print("\nSite packages:", "\n".join(site.getsitepackages()))