"""Setup configuration for AI Error Tutor"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ai-error-tutor",
    version="1.0.0",
    author="AI Error Tutor Team",
    description="Educational compiler error explanation system using T5 transformers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Education",
        "Topic :: Education",
        "Topic :: Software Development :: Compilers",
    ],
    python_requires=">=3.8",
    install_requires=[
        "torch>=2.0.1",
        "transformers>=4.30.2",
        "datasets>=2.13.0",
        "numpy>=1.24.3",
        "pandas>=2.0.2",
        "nltk>=3.8.1",
        "rouge-score>=0.1.2",
        "sentence-transformers>=2.2.2",
        "click>=8.1.3",
        "colorama>=0.4.6",
        "pyyaml>=6.0",
        "scikit-learn>=1.2.2",
        "tqdm>=4.65.0",
        "pytest>=7.3.1",
    ],
    entry_points={
        "console_scripts": [
            "ai-tutor=src.cli:cli",
        ],
    },
)
