#!/usr/bin/env python3
"""
Setup script for Sequential Spatial Function Composition Framework (SSFCF)
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README_FINAL.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="ssfcf-framework",
    version="1.0.0",
    author="Basil Yahya Abdullah",
    author_email="[contact information]",
    description="Sequential Spatial Function Composition Framework for Interpretable Function Approximation",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/[username]/ssfcf-framework",
    project_urls={
        "Bug Tracker": "https://github.com/[username]/ssfcf-framework/issues",
        "Documentation": "https://github.com/[username]/ssfcf-framework/blob/main/docs/",
        "Research Paper": "https://github.com/[username]/ssfcf-framework/blob/main/SSFCF_Final_Research_Paper.md",
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Mathematics",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Medical Science Apps.",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0.0",
            "pytest-cov>=3.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.910",
        ],
        "docs": [
            "sphinx>=4.0.0",
            "sphinx-rtd-theme>=1.0.0",
        ],
        "examples": [
            "jupyter>=1.0.0",
            "ipykernel>=6.0.0",
        ],
        "optimization": [
            "optuna>=3.0.0",
            "ray>=2.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "ssfcf-demo=ssfcf.examples.quick_demo:main",
            "ssfcf-benchmark=ssfcf.utils.benchmarks:main",
        ],
    },
    include_package_data=True,
    package_data={
        "ssfcf": [
            "data/*.json",
            "data/*.csv",
            "examples/*.py",
        ],
    },
    keywords=[
        "function approximation",
        "interpretable machine learning",
        "sequential composition",
        "spatial transformations",
        "sigmoid functions",
        "mathematical modeling",
        "signal processing",
        "medical applications",
        "engineering design",
        "climate analysis",
    ],
    zip_safe=False,
)
