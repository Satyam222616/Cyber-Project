from setuptools import setup, find_packages

setup(
    name='cyber_project',
    version='1.0.0',
    packages=find_packages(),
    install_requires=[
        'spiderfoot','netlas','streamlit','requests','pandas','pytest'
    ],
)
