import os
from google.genai import types
from config import MAX_CHARS

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get and return the content of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Target file path to be read",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        abs_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_path, file_path))
        if os.path.commonpath([abs_path, target_file_path]) != abs_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        file = open(target_file_path)
        file_text = file.read(MAX_CHARS)
        if file.read(1):
            file_text += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_text
    except Exception as e:
        return f"Error: {e}"
        
    