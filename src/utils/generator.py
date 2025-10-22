import os

def create_directories(base_path, structure):
    for folder, files in structure.items():
        folder_path = os.path.join(base_path, folder)
        os.makedirs(folder_path, exist_ok=True)
        for file in files:
            file_path = os.path.join(folder_path, file)
            with open(file_path, "w", encoding="utf-8") as f:
                if file.endswith(".py"):
                    f.write(f'"""\nModule: {file}\n"""\n')
                elif file.endswith(".yaml"):
                    f.write("# Configuration placeholder\n")
                elif file.endswith(".md"):
                    f.write(f"# {file.replace('.md', '').replace('_', ' ').title()}\n")
                elif file.endswith(".ipynb"):
                    f.write("")
                elif file.endswith(".sh"):
                    f.write("#!/bin/bash\n")
                else:
                    f.write("")

def create_root_files(base_path, files_dict):
    for name, content in files_dict.items():
        with open(os.path.join(base_path, name), "w", encoding="utf-8") as f:
            f.write(content)
