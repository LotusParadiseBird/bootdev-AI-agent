import os.path
import subprocess
import sys
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    full_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    full_working_directory_path = os.path.abspath(working_directory)

    if not full_file_path.startswith(full_working_directory_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(full_file_path):
        return f'Error: File "{file_path}" not found'

    if not full_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    

    try:
        completed_process = subprocess.run([sys.executable] + [full_file_path] + args, timeout=30, capture_output=True, cwd=full_working_directory_path, text=True)
        #print("process completed")
        print(completed_process.stderr)
        print(completed_process.stdout)
        
        results_list = []
        results_list.append(f'STDOUT: {completed_process.stdout}')
        results_list.append(f'STDERR: {completed_process.stderr}')

        if completed_process.returncode != 0:
            results_list.append(f'Process exited with code {completed_process.returncode}')
        
        if not results_list:
            return "No output produced"

        #print(results_list)
        return "\n".join(results_list)



    except Exception as e:
        print("exception raised!")
        return f'Error: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python code contained in a file at the provided filepath using the provided arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filepath of the file containing the python code to be run, relative to the working directory."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="A list of arguments for the python code specified in the file at file_path."
            )
        }
    )
)