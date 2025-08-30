import os
from google import genai

from decorators import print_return, try_return_exception

schema_write_file = genai.types.FunctionDeclaration(
    name="write_file",
    description="Writes data in the specified file, constrained to the working directory.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "file_path": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The path to the file we would like to create and write/overwrite, relative to the working directory.",
            ),
            "content": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="content that we would like to write in the specified file",
            ),
        },
    ),
)


@print_return
@try_return_exception
def write_file(working_directory, file_path, content):
    working_dir_abs_path = os.path.abspath(os.path.join(working_directory))
    absolute_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not absolute_path.startswith(working_dir_abs_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(absolute_path):
        if not os.path.exists(working_directory):
            os.makedirs(working_dir_abs_path)
        with open(absolute_path, "w") as file:
            pass
    with open(absolute_path, "w") as file:
        file.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
