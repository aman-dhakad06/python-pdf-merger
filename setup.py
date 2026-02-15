from setuptools import setup, find_packages

setup(
    name="pdf-merger-tool",
    version="1.0.0",
    packages=find_packages(),
    install_requires=["PyPDF2"],
    entry_points={
        "console_scripts": [
            "pdfmerge=main:main"
        ]
    }
)
