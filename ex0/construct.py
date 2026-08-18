from sys import executable, prefix, base_prefix
import os
import site

if prefix != base_prefix:
    print("\nMATRIX STATUS: Welcome to the construct\n")

    print(f"Current Python: {executable}")
    print(f"Virtual Environment: {os.path.basename(prefix)}")
    print(f"Environment Path: {prefix}\n")

    print("SUCCESS: You're in an isolated environment!\n"
          "Safe to install packages without affecting\n"
          "the global system.\n")
    path = site.getsitepackages()
    print("Package installation path:\n"
          f"{path[0]}")

else:
    print("\nMATRIX STATUS: You're still plugged in\n")

    print(f"Current Python: {executable}")
    print("Virtual Environment: None detected\n")

    print(
        "WARNING: You're in the global environment!\n"
        "The machines can see everything you install.\n")

    print(
        "To enter the construct, run:\n"
        "python -m venv matrix_env\n"
        "source matrix_env/bin/activate # On Unix\n"
        "matrix_env\\Scripts\\activate # On Windows\n")

    print("Then run this program again.")
