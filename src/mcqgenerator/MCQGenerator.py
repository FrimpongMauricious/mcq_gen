import os
import json
import pandas as pd
from  dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI
from mcqgenerator.utils import save_json, load_json,read_file,get_table_data
from mcqgenerator.logger import logging
from langchain.prompts import PromptTemplate

from langchain.chains import LLMChain
from langchain.chains import SequentialChain

load_dotenv()
key=os.getenv("OPENAI_API_KEY")
llm=ChatOpenAI(temperature=0.8,openai_api_key=key,model_name="gpt-3.5-turbo")
TEMPLATE="""
text: {text}
You are an expert MCQ generator.
Your task is to generate {number} multiple choice questions (MCQs) based on the provided text
for {grade} grade students.
Make sure questions are not repeaated and the questions are in {tone} tone.
Also make sure that the questions conform to the text provided.
Each question should have 4 options with one correct answer.
### RESONSE_JSON:
{response_json}

"""

quiz_template=PromptTemplate(
    input_variables=['text','number','grade','tone','response_json'],
    template=TEMPLATE
)

quiz_chain=LLMChain(llm=llm,prompt=quiz_template,output_key='quiz',verbose=True)

analysis_template=PromptTemplate(
    input_variables=['quiz'],
    template="""
    You are an expert grammariand and writer.
    Given the quiz: {quiz}
    You are to analyze the quiz to check if it conginitively matches the grade level 
    and the understanding level of the students.
    you are to use at most 50 words for this analysis.
    If you find any, parahrase that question to match the grade level and understanding level of the students.
    
    
    """
)
analysis_chain=LLMChain(llm=llm,prompt=analysis_template,output_key='analysis',verbose=True)

generate_analyze_chain=SequentialChain(
    chains=[quiz_chain,analysis_chain],
    input_variables=['text','number','grade','tone','response_json'],
    output_variables=['quiz','analysis'],
    verbose=True
)