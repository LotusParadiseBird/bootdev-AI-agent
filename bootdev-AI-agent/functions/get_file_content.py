import os.path
from config import *
from google.genai import types

def get_file_content(working_directory, file_path):
    full_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    full_working_directory_path = os.path.abspath(working_directory)
    #print(repr(full_file_path))
    #print(repr(full_working_directory_path))
    if not full_file_path.startswith(full_working_directory_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
    if not os.path.isfile(full_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(full_file_path, "r") as f:
            file_content_string = f.read()

        if len(file_content_string) > MAX_CHARS:
            file_content_string = file_content_string[:MAX_CHARS] + f'[...File "{file_path}" truncated at 10000 characters]'
            
        return file_content_string
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a specified file up to a limit of 10000 characters, constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filepath of the file to be read, relative to the working directory."
            )
        }
    )
)



    
