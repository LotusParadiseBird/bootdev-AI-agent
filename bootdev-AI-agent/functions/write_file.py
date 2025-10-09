import os.path
from google.genai import types

def write_file(working_directory, file_path, content):
    full_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    full_working_directory_path = os.path.abspath(working_directory)

    if not full_file_path.startswith(full_working_directory_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        with open(full_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes provided content into a file at the provided filepath, constrained to the working directory. If the file path provided doesn't exist, the file is created.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filepath of the file to be written to, relative to the working directory."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text or content to be written to the file specified by file_path."
            )
        }
    )
)