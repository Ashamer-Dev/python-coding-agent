import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs python file relative to the working directory. Returns standard output, standard error and/or exit code.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file, relative to the working directory.",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Optional command line arguments passed to the python script.",
                }
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_directory_absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(
            os.path.join(working_directory_absolute_path, file_path)
        )
        valid_target_file = (
            os.path.commonpath([working_directory_absolute_path, target_file])
            == working_directory_absolute_path
        )
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
            
        command = ["python", target_file]

        if args is not None:
            command.extend(args)
        completed_process = subprocess.run(command, cwd=working_directory_absolute_path, capture_output=True, text=True, timeout=30)

        output_string = []
        
        if completed_process.returncode != 0:
            output_string.append("Process exited with code X") 
        if not completed_process.stdout and not completed_process.stderr:
            output_string.append("No output produced")
        output_string.append(f"STDOUT: {completed_process.stdout}")
        output_string.append(f"STDERR: {completed_process.stderr}")

        return "\n".join(output_string)
            
            
        
    except Exception as e:
        return f"Error: executing Python file: {e}"