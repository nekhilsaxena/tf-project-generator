import os

def create_directory_structure(directories):
    for path in directories:
        os.makedirs(path, exist_ok=True)

def write_file(filepath, content):
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
