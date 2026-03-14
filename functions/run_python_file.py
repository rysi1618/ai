import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_file[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args:
            command.extend(args)
        run_result = subprocess.run(
            command, cwd=abs_working_dir, capture_output=True, text=True, timeout=30
            )
        output = []
        if run_result.returncode != 0:
            output.append(f"Process exited with code {run_result.returncode}")
        if not run_result.stdout and not run_result.stderr:
            output.append("No output produced")
        if run_result.stdout:
            output.append(f"STDOUT:\n{run_result.stdout}")
        if run_result.stderr:
            output.append(f"STDERR:\n{run_result.stderr}")
        return "n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a Python file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file that should be executed, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An array of optional command line arguments to be passed to the executing Python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Individual optional command line arguments from args array",
                ),
            )
        },
    ),
)