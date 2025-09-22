from setuptools import setup, find_packages

setup(
    name='mcqgenerator',
    author='mauricious frimpong',
    author_email='mauriciusfrimpong@gmail.com', 
    version='0.1.0',  
    install_requires=['openai','langchain','streamlit','python-dotenv','PyPDF2'],
    packages=find_packages()
)
 
