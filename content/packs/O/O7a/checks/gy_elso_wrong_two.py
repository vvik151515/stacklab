folder.git("init", "-q")
folder.commit("Kiírja a csomaglistát", "pakolas.py", "README.md")
folder.write(".gitignore", "*.log\n__pycache__/")
folder.commit("Kihagyja a naplót és a gyorsítótárat", ".gitignore")
