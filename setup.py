from setuptools import setup, find_packages

setup(
    name="kdp-metadata-optimizer",
    version="0.1.0",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "kdp-optimize=kdp_metadata_optimizer.cli:main",
        ],
    },
    python_requires=">=3.8",
    description="Python CLI that validates and optimizes KDP book metadata with territory-aware scenario comparisons",
    url="https://github.com/asdale-dynamics/kdp-metadata-optimizer",
    license="MIT",
)