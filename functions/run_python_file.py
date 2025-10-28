import os 
import subprocess
from google.genai import types

def run_python_file(working_directory: str, file_path: str, args = []):
    abs_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not abs_file_path.startswith(abs_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    
    if not abs_file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    
    try: 
        final_args = ['python3', file_path]
        final_args.extend(args)
        output = subprocess.run(
            final_args, 
            cwd=abs_dir, 
            check=True, 
            timeout=30,
            capture_output=True,
        )
        final_string =  f'''
            STDOUT: {output.stdout.decode('utf-8')}
            STDERR: {output.stderr.decode('utf-8')}
        '''
        
        if output.stdout == '' and output.stderr == '':
            final_string = 'No output produced.\n'
        if output.returncode != 0:
            final_string += f'Process exited with code {output.returncode}.\n'
            
        return final_string
    
    except subprocess.CalledProcessError as e:
        return f'Error: Python script "{file_path}" failed with exit code {e.returncode}.'

    except Exception as e:
        return f'Error: An unexpected error occurred while executing "{file_path}": {e}'
    
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file with the python3 interpreter. Accepts additional CLI args as an optional array.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
            ),
        },
    ),
)