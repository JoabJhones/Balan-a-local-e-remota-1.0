from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="sistema-pesagem-veiculos",
    version="1.0.0",
    author="Sistema de Pesagem",
    author_email="contato@sistema-balanca.com",
    description="Sistema completo para pesagem de veículos com interface moderna",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/JoabJhones/Balan-a-local-e-remota-1.0",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Manufacturing",
        "Topic :: Scientific/Engineering :: Interface Engine/Protocol Translator",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: Microsoft :: Windows",
        "Environment :: Win32 (MS Windows)",
        "Natural Language :: Portuguese (Brazilian)",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.800",
        ],
    },
    entry_points={
        "console_scripts": [
            "sistema-balanca=sistema_balanca.main:main",
            "receptor-peso=sistema_balanca.receptor:main",
        ],
    },
    include_package_data=True,
    package_data={
        "sistema_balanca": ["*.ico", "*.db"],
    },
    keywords="balança, pesagem, veículos, industrial, automação, serial, tcp/ip",
    project_urls={
        "Bug Reports": "https://github.com/JoabJhones/Balan-a-local-e-remota-1.0/issues",
        "Source": "https://github.com/JoabJhones/Balan-a-local-e-remota-1.0",
        "Documentation": "https://github.com/JoabJhones/Balan-a-local-e-remota-1.0/wiki",
    },
)