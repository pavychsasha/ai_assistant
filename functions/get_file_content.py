import os
import config
from decorators import print_return, try_return_exception

from google import genai

schema_get_file_content = genai.types.FunctionDeclaration(
    name="get_file_content",
    description="Writes data in the specified file, constrained to the working directory.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "file_path": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The path to the file we would like to read, relative to the working directory.",
            ),
        },
    ),
)


@print_return
@try_return_exception
def get_file_content(working_directory, file_path):
    working_dir_abs_path = os.path.abspath(os.path.join(working_directory))
    absolute_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not absolute_path.startswith(working_dir_abs_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(absolute_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(absolute_path, "r") as f:
        file_content = f.read(config.MAX_CHARS)
        if f.read(1):
            print(
                f'[...File "{working_directory}/{
                    file_path
                }" truncated at 10000 characters]'
            )
    return file_content
