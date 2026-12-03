import sys
import importlib.util

print("Python version:", sys.version)

if importlib.util.find_spec("django"):
    import django
    print("Django version:", django.get_version())
else:
    print("Django is not installed.")
    print("Install using: python -m pip install django")