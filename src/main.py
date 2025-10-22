import argparse
import os
import subprocess
import sys
from .utils.file_ops import create_directory_structure, write_file
from .utils.templates import (
    get_readme_template,
    get_requirements_template,
    get_setup_template,
    get_pyproject_template,
    get_gitignore_template,
    get_license_text,
    get_yaml_template,
    get_notebook_template,
    get_script_template,
    get_pipeline_template,
    get_src_file_template,
)
from .utils.logger import get_logger

logger = get_logger(__name__)

def init_git_repo(base_path):
    try:
        subprocess.run(["git", "init"], cwd=base_path, check=True, capture_output=True)
        subprocess.run(["git", "add", "."], cwd=base_path, check=True)
        subprocess.run(["git", "commit", "-m", "Initial project structure"], cwd=base_path, check=True)
        logger.info("Git repository initialized.")
    except Exception as e:
        logger.warning(f"Failed to initialize Git repo: {e}")

def create_virtual_env(base_path):
    venv_path = os.path.join(base_path, "venv")
    try:
        subprocess.run([sys.executable, "-m", "venv", venv_path], check=True)
        logger.info("Virtual environment created successfully.")
        return venv_path
    except subprocess.CalledProcessError as e:
        logger.warning(f"Failed to create virtual environment: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="TensorFlow Project Generator")
    parser.add_argument("--name", required=True, help="Project name")
    parser.add_argument("--author", required=True, help="Author name")
    parser.add_argument("--description", required=True, help="Project description")
    parser.add_argument("--license", default="MIT", choices=["MIT", "Apache-2.0", "GPLv3"])
    parser.add_argument("--no-venv", action="store_true", help="Skip virtual env creation")
    args = parser.parse_args()

    project_name = args.name
    base_path = os.path.join(os.getcwd(), project_name)
    logger.info(f"Creating project '{project_name}'...")

    # Folder structure
    structure = [
        f"{project_name}/config",
        f"{project_name}/data/raw",
        f"{project_name}/data/processed",
        f"{project_name}/data/external",
        f"{project_name}/notebooks",
        f"{project_name}/src/data",
        f"{project_name}/src/models",
        f"{project_name}/src/utils",
        f"{project_name}/scripts",
        f"{project_name}/models/checkpoints",
        f"{project_name}/models/saved_model",
        f"{project_name}/tests",
        f"{project_name}/docs",
        f"{project_name}/outputs/logs",
        f"{project_name}/outputs/figures",
        f"{project_name}/outputs/predictions"
    ]
    create_directory_structure(structure)

    # Write boilerplate files
    write_file(f"{project_name}/README.md", get_readme_template(args))
    write_file(f"{project_name}/requirements.txt", get_requirements_template())
    write_file(f"{project_name}/setup.py", get_setup_template())
    write_file(f"{project_name}/pyproject.toml", get_pyproject_template(args))
    write_file(f"{project_name}/.gitignore", get_gitignore_template())
    write_file(f"{project_name}/LICENSE", get_license_text(args.license, args.author))

    # Config YAMLs
    for fname in ["config.yaml", "model_params.yaml", "paths.yaml"]:
        write_file(os.path.join(project_name, "config", fname), get_yaml_template(fname))

    # Notebooks
    for i, nb in enumerate([
        "01_exploration.ipynb",
        "02_feature_engineering.ipynb",
        "03_model_prototyping.ipynb",
        "04_visualization.ipynb"
    ]):
        write_file(os.path.join(project_name, "notebooks", nb), get_notebook_template(nb))

    # Scripts
    for script in ["download_data.sh", "train_model.py", "evaluate_model.py", "predict.py", "export_model.py"]:
        write_file(os.path.join(project_name, "scripts", script), get_script_template(script))

    # src files
    for folder, files in {
        "data": ["load_data.py", "preprocess.py", "feature_engineering.py"],
        "models": ["build_model.py", "train.py", "evaluate.py"],
        "utils": ["logger.py", "metrics.py", "visualization.py"]
    }.items():
        for f in files:
            write_file(os.path.join(project_name, "src", folder, f), get_src_file_template(f))

    write_file(os.path.join(project_name, "src", "pipeline.py"), get_pipeline_template())

    # Placeholder tests
    test_files = [
        "tests/test_data.py",
        "tests/test_model.py",
        "tests/test_utils.py",
        "tests/conftest.py"
    ]
    for f in test_files:
        write_file(os.path.join(project_name, f), "# TODO: Add tests\n")

    # Placeholder docs
    doc_files = [
        "docs/index.md",
        "docs/data_description.md",
        "docs/model_design.md",
        "docs/results.md"
    ]
    for f in doc_files:
        title = os.path.basename(f).replace(".md","").replace("_"," ").title()
        write_file(os.path.join(project_name, f), f"# {title}\n\nTODO: Add documentation.\n")

    # Git + venv
    init_git_repo(base_path)
    if not args.no_venv:
        venv_path = create_virtual_env(base_path)
        # install_requirements(venv_path, base_path)  # skipped for speed

    logger.info(f"Project '{project_name}' created successfully at {base_path}")

if __name__ == "__main__":
    main()
