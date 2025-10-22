from datetime import datetime

# README, requirements, setup
def get_readme_template(args):
    return f"""# {args.name}

{args.description}

## Author
{args.author}

## Project Structure
- `config/` - configuration YAMLs
- `data/` - raw, processed, and external datasets
- `notebooks/` - exploration, feature engineering, prototyping, visualization
- `src/` - source code for data, models, utils, and pipeline
- `scripts/` - scripts for training, evaluation, prediction, etc.
- `models/` - checkpoints and saved models
- `tests/` - unit tests
- `docs/` - documentation
- `outputs/` - logs, figures, predictions
"""

def get_requirements_template():
    return """tensorflow>=2.10.0
numpy
pandas
scikit-learn
matplotlib
seaborn
pyyaml
"""

def get_setup_template():
    return """from setuptools import setup, find_packages

setup(
    name='your_project',
    version='0.1.0',
    packages=find_packages('src'),
    package_dir={'': 'src'},
    install_requires=[
        'tensorflow>=2.10.0',
        'numpy',
        'pandas',
        'scikit-learn',
        'matplotlib',
        'seaborn',
        'pyyaml'
    ]
)
"""

def get_pyproject_template(args):
    return f"""[build-system]
requires = ["setuptools", "wheel"]

[project]
name = "{args.name}"
version = "0.1.0"
description = "{args.description}"
authors = [{{ name = "{args.author}" }}]
"""

# Gitignore
def get_gitignore_template():
    return """# Python
__pycache__/
*.pyc
*.pyo
*.pyd
*.pdb
*.egg-info/
*.egg

# Virtual environment
venv/
env/
ENV/
.venv/

# Jupyter Notebook
.ipynb_checkpoints/

# OS files
.DS_Store
Thumbs.db

# Outputs
outputs/
models/checkpoints/
"""

# LICENSE
def get_license_text(license_type, author):
    year = datetime.now().year
    if license_type == "MIT":
        return f"""MIT License

Copyright (c) {year} {author}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
"""
    elif license_type == "Apache-2.0":
        return f"""Apache License 2.0

Copyright (c) {year} {author}

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
"""
    elif license_type == "GPLv3":
        return f"""GNU GPL v3

Copyright (c) {year} {author}

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License.
"""
    else:
        return f"{license_type} license placeholder"

# YAML configs
def get_yaml_template(fname):
    if fname == "config.yaml":
        return """# Global configuration
project_name: YOUR_PROJECT
data_dir: data/
models_dir: models/
outputs_dir: outputs/
"""
    elif fname == "model_params.yaml":
        return """# Model hyperparameters
learning_rate: 0.001
batch_size: 32
epochs: 50
"""
    elif fname == "paths.yaml":
        return """# Paths for datasets and external resources
raw_data: data/raw/
processed_data: data/processed/
external_data: data/external/
"""
    else:
        return f"# {fname} placeholder\n"

# Notebooks
def get_notebook_template(fname):
    return f"""# {fname}
# Jupyter notebook placeholder
# Add exploration, visualization, or modeling code here.
"""

# Scripts
def get_script_template(fname):
    if fname.endswith(".sh"):
        return f"""#!/bin/bash
# {fname} shell script placeholder
# Add commands to download datasets or preprocess
"""
    else:
        return f"""# {fname} Python script placeholder
# Add code for training, evaluation, prediction, or exporting models
"""

# Source code files
def get_src_file_template(fname):
    return f"""# {fname} placeholder
# Add your Python code here
"""

def get_pipeline_template():
    return """# pipeline.py placeholder
# Import data loaders, preprocessing, model training, and evaluation
"""
