import os

from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads contents of the file relative to the working directory, providing its contents as a string. Files longer than 10000 characters are truncated, and a note about the truncation is appended to the end.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file, relative to the working directory.",
                },
            },
            "required": ["file_path"],
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:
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
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
            return file_content_string

    except Exception as e:
        return f"Error: {e}"
