"""
Setup script for Video Content Growth and Optimization System
"""

from setuptools import setup, find_packages
import os

# Read README file
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="video-optimizer",
    version="1.0.0",
    author="Video Optimizer AI",
    author_email="contact@video-optimizer.ai",
    description="AI-powered video content growth and optimization system for YouTube and TikTok creators",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/video-optimizer/video-optimizer",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Content Creators",
        "Topic :: Multimedia :: Video",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "mypy>=0.991",
        ],
        "gpu": [
            "torch[cuda]>=2.0.0",
            "torchaudio[cuda]>=2.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "video-optimizer=video_optimizer_cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "video_optimizer": ["*.json", "*.yaml", "*.txt"],
    },
    keywords="video optimization youtube tiktok ai content creator viral growth",
    project_urls={
        "Bug Reports": "https://github.com/video-optimizer/video-optimizer/issues",
        "Source": "https://github.com/video-optimizer/video-optimizer",
        "Documentation": "https://video-optimizer.readthedocs.io/",
    },
)