from setuptools import setup, find_packages

setup(
    name="derivations",
    version="0.2",
    packages=find_packages(),
    install_requires=[
        "nltk"
    ],
    description="A package to print leftmost, rightmost, top-down, and bottom-up derivations from NLTK parse trees.",
    author="Duraisamy",
    author_email="durai.varshith@gmail.com",
    url="https://github.com/DURAI0706/derivations.git",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires='>=3.6',
)
