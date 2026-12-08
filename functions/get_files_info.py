import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_directory_absolute_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(
            os.path.join(working_directory_absolute_path, directory)
        )
        valid_target_dir = (
            os.path.commonpath([working_directory_absolute_path, target_dir])
            == working_directory_absolute_path
        )
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        dir_contents = os.listdir(target_dir)

        file_descriptions = []

        for file in dir_contents:
            file_path = os.path.join(target_dir, file)
            file_descriptions.append(
                f"- {file}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}"
            )
        return "\n".join(file_descriptions)
    except Exception as e:
        return f"Error: {e}"
