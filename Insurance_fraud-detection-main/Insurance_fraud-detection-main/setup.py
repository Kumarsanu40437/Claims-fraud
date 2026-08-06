"""Setup configuration for insurance fraud detection system"""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="insurance-fraud-detection",
    version="1.0.0",
    author="Fraud Detection Team",
    description="ML-powered insurance fraud detection with organized fraud ring detection",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "pandas>=2.0.0",
        "numpy>=1.24.0",
        "scikit-learn>=1.3.0",
        "lightgbm>=4.0.0",
        "torch>=2.0.0",
        "networkx>=3.0",
        "shap>=0.42.0",
        "fastapi>=0.100.0",
        "uvicorn>=0.24.0",
        "anthropic>=0.21.0",
        "langchain>=0.1.0",
        "faker>=18.0.0",
    ],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
)
