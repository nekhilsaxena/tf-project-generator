from setuptools import setup, find_packages

setup(
    name="tf_project_generator",
    version="0.1.0",
    description="A generator for TensorFlow project templates",
    author="Nekhil Saxena",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "tensorflow>=2.10.0",
        "numpy",
        "pandas"
    ],
    entry_points={
        "console_scripts": [
            "generate-tf-project = src.main:main"
        ]
    },
)
