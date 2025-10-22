# TensorFlow Project Generator

A Python command-line tool to automatically generate well-structured TensorFlow or machine learning project templates. Designed for consistent, professional repositories with best-practice folder structures, boilerplate code, and placeholders.

## Features

- Creates complete project directory structure including `src/`, `tests/`, `docs/`, `notebooks/`, `scripts/`, `data/`, and more.
- Generates boilerplate files:
  - `README.md`, `LICENSE`, `.gitignore`
  - `setup.py`, `pyproject.toml`, `requirements.txt`
  - Placeholder Python modules, notebooks, and scripts
- Includes basic configuration YAML files
- Optionally initializes Git and virtual environments
- Customizable project metadata: name, author, description, and license

## Installation

Clone the repository and install dependencies:

git clone <your-generator-repo-url>
cd project-template-generator
pip install -r requirements.txt

## Usage

Generate a new project with your desired metadata:

python -m src.main \
 --name "EarthquakeRisk" \
 --author "Nekhil Saxena" \
 --description "Risk assessment model using global earthquake dataset" \
 --license MIT
Optional flags:

--no-venv — Skip virtual environment creation

This will create a folder EarthquakeRisk with all the directories, boilerplate code, tests, docs, and placeholders ready to go.

## Folder Structure

Typical generated project structure:

EarthquakeRisk/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── setup.py
├── pyproject.toml
├── config/
├── data/
├── notebooks/
├── src/
├── scripts/
├── models/
├── tests/
├── docs/
└── outputs/

## Contributing

Contributions are welcome! Feel free to submit pull requests for improvements, bug fixes, or additional templates.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
