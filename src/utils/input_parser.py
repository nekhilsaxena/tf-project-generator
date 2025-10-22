import argparse

def parse_arguments():
    parser = argparse.ArgumentParser(description="TensorFlow Project Generator")

    parser.add_argument("--name", required=True, help="Project name (e.g., earthquake-risk-assessment-tf)")
    parser.add_argument("--author", required=True, help="Author name")
    parser.add_argument("--description", default="TensorFlow-based ML project", help="Short project description")
    parser.add_argument("--path", default=".", help="Base path where the project will be generated")

    return parser.parse_args()
