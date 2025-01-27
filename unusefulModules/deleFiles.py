import os

# Get a list of installed packages
packages = os.popen('pip freeze').read().splitlines()

# Uninstall each package
for package in packages:
    os.system(f'pip uninstall -y {package}')
