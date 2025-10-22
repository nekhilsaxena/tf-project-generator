# A little janky, but it works for now

import os
import stat
import shutil
import subprocess

TEST_PROJECT_NAME = "sample_tf_project"

def remove_readonly(func, path, excinfo):
    os.chmod(path, stat.S_IWRITE)
    func(path)

def setup_module(module):
    if os.path.exists(TEST_PROJECT_NAME):
        shutil.rmtree(TEST_PROJECT_NAME, onerror=remove_readonly)

def teardown_module(module):
    if os.path.exists(TEST_PROJECT_NAME):
        shutil.rmtree(TEST_PROJECT_NAME, onerror=remove_readonly)

def test_project_creation():
    print(f"Generating project '{TEST_PROJECT_NAME}'...")

    try:
        subprocess.run([
            "python", "-m", "src.main",
            "--name", TEST_PROJECT_NAME,
            "--author", "Test Author",
            "--description", "Test project with Git and License",
            "--license", "MIT"
        ], check=True, cwd=os.getcwd())
    except subprocess.CalledProcessError:
        print("Project generation failed!")
        return

    # Full list of expected files and folders
    expected_items = [
        TEST_PROJECT_NAME,
        os.path.join(TEST_PROJECT_NAME, "README.md"),
        os.path.join(TEST_PROJECT_NAME, "LICENSE"),
        os.path.join(TEST_PROJECT_NAME, ".gitignore"),
        os.path.join(TEST_PROJECT_NAME, "requirements.txt"),
        os.path.join(TEST_PROJECT_NAME, "setup.py"),
        os.path.join(TEST_PROJECT_NAME, "pyproject.toml"),
        # Configs
        os.path.join(TEST_PROJECT_NAME, "config", "config.yaml"),
        os.path.join(TEST_PROJECT_NAME, "config", "model_params.yaml"),
        os.path.join(TEST_PROJECT_NAME, "config", "paths.yaml"),
        # Data folders
        os.path.join(TEST_PROJECT_NAME, "data", "raw"),
        os.path.join(TEST_PROJECT_NAME, "data", "processed"),
        os.path.join(TEST_PROJECT_NAME, "data", "external"),
        # Notebooks
        os.path.join(TEST_PROJECT_NAME, "notebooks", "01_exploration.ipynb"),
        os.path.join(TEST_PROJECT_NAME, "notebooks", "02_feature_engineering.ipynb"),
        os.path.join(TEST_PROJECT_NAME, "notebooks", "03_model_prototyping.ipynb"),
        os.path.join(TEST_PROJECT_NAME, "notebooks", "04_visualization.ipynb"),
        # src
        os.path.join(TEST_PROJECT_NAME, "src", "pipeline.py"),
        os.path.join(TEST_PROJECT_NAME, "src", "data", "load_data.py"),
        os.path.join(TEST_PROJECT_NAME, "src", "data", "preprocess.py"),
        os.path.join(TEST_PROJECT_NAME, "src", "data", "feature_engineering.py"),
        os.path.join(TEST_PROJECT_NAME, "src", "models", "build_model.py"),
        os.path.join(TEST_PROJECT_NAME, "src", "models", "train.py"),
        os.path.join(TEST_PROJECT_NAME, "src", "models", "evaluate.py"),
        os.path.join(TEST_PROJECT_NAME, "src", "utils", "logger.py"),
        os.path.join(TEST_PROJECT_NAME, "src", "utils", "metrics.py"),
        os.path.join(TEST_PROJECT_NAME, "src", "utils", "visualization.py"),
        # Scripts
        os.path.join(TEST_PROJECT_NAME, "scripts", "download_data.sh"),
        os.path.join(TEST_PROJECT_NAME, "scripts", "train_model.py"),
        os.path.join(TEST_PROJECT_NAME, "scripts", "evaluate_model.py"),
        os.path.join(TEST_PROJECT_NAME, "scripts", "predict.py"),
        os.path.join(TEST_PROJECT_NAME, "scripts", "export_model.py"),
        # Models folders
        os.path.join(TEST_PROJECT_NAME, "models", "checkpoints"),
        os.path.join(TEST_PROJECT_NAME, "models", "saved_model"),
        # Tests
        os.path.join(TEST_PROJECT_NAME, "tests", "test_data.py"),
        os.path.join(TEST_PROJECT_NAME, "tests", "test_model.py"),
        os.path.join(TEST_PROJECT_NAME, "tests", "test_utils.py"),
        os.path.join(TEST_PROJECT_NAME, "tests", "conftest.py"),
        # Docs
        os.path.join(TEST_PROJECT_NAME, "docs", "index.md"),
        os.path.join(TEST_PROJECT_NAME, "docs", "data_description.md"),
        os.path.join(TEST_PROJECT_NAME, "docs", "model_design.md"),
        os.path.join(TEST_PROJECT_NAME, "docs", "results.md"),
        # Outputs
        os.path.join(TEST_PROJECT_NAME, "outputs", "logs"),
        os.path.join(TEST_PROJECT_NAME, "outputs", "figures"),
        os.path.join(TEST_PROJECT_NAME, "outputs", "predictions"),
        # Git
        os.path.join(TEST_PROJECT_NAME, ".git")
    ]

    all_passed = True
    for item in expected_items:
        if os.path.exists(item):
            print(f"Found: {item}")
        else:
            print(f"Missing: {item}")
            all_passed = False

    if all_passed:
        print(f"Test passed! Project '{TEST_PROJECT_NAME}' created successfully.")
    else:
        print(f"Test failed: Some expected files or folders are missing.")
