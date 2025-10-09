import os.path
from google.genai import types

def get_files_info(working_directory, directory="."):
    #print(repr(working_directory))
    #print(repr(directory))
    #if directory.startswith("/"):
    #    directory = directory[1:]
    joined_path = os.path.join(working_directory, directory)
    full_working_directory_path = os.path.abspath(working_directory)
    #print(full_working_directory_path)
    #print(joined_path)
    full_directory_path = os.path.abspath(joined_path)
    #print(full_directory_path)
    if not full_directory_path.startswith(full_working_directory_path) and full_directory_path != full_working_directory_path:
        return 'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_directory_path):
        return 'Error: "{directory}" is not a directory'

    try:
        files_info = []
        for d in os.listdir(full_directory_path):
            full_path = os.path.join(full_directory_path, d)
            files_info.append(f"- {d}: file_size={os.path.getsize(full_path)} bytes, is_dir={os.path.isdir(full_path)}")
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files int he specified directory along with their sizes, constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself."
            )
        }
    )
)
    

