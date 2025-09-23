import os
import json
import PyPDF2
import traceback

def read_file(file):
    if file.name.endswith('.pdf'):
        try:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            print(f"Error reading PDF file: {e}")
    elif file.name.endswith('.txt'):
        try:
            return file.read().decode('utf-8')
        except Exception as e:
            print(f"Error reading text file: {e}")
    else:
        raise ValueError("Unsupported file format. Please upload a PDF or TXT file.")
    
def get_table_data(quiz_str):
    try:
        quiz_dict=json.loads(quiz_str)
        quiz_table_data=[]   
        
        
        for key,value in quiz_dict.items():
            mcq=value['mcq']
            options=" ||".join(
                [
                    f"{options} -> {options_value}" for options,options_value in  value['options'].items()
                    
                ]
                )
            correct=value['correct']
            quiz_table_data.append(
                 {
                    "mcq":mcq,
                    "choices":options,
                    "correct":correct
                 } 
            )
                
                
    except Exception as e:
        traceback.print_exception(type(e), e, e.__traceback__) 
            