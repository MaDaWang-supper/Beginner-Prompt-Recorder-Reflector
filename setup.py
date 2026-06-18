"""
提示词优化记录工具 - 安装配置
"""

from setuptools import setup, find_packages

setup(
    name="prompt-optimizer",
    version="1.3.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="一个用于记录和优化AI提示词的桌面应用程序",
    long_description=open("README.md", "r", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/prompt-optimizer",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "pystray>=0.19.0",
        "Pillow>=9.0.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: Microsoft :: Windows",
    ],
)
