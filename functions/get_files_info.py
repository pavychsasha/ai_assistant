import os
from decorators import print_return
from google import genai

schema_files_info = genai.types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "directory": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def get_directory_stats(abs_path: str):
    try:
        dir_objects = os.listdir(abs_path)
        res = []
        for obj in dir_objects:
            obj_abs_path = abs_path + f"/{obj}"
            res.append(
                f"- {obj}, file_size={os.path.getsize(obj_abs_path)} bytes, is_dir={
                    os.path.isdir(obj_abs_path)
                }"
            )
        return "\n".join(res)
    except Exception as ex:
        return f"Error listing files: {ex.message}"


@print_return
def get_files_info(working_directory, directory="."):
    working_dir_abs_path = os.path.abspath(os.path.join(working_directory))
    absolute_path = os.path.abspath(os.path.join(working_directory, directory))
    if not absolute_path.startswith(working_dir_abs_path):
        return f'Error: Cannot list "{
            directory
        }" as it is outside the permitted working directory'

    if not os.path.isdir(absolute_path):
        return f'Error: "{directory}" is not a directory'

    return get_directory_stats(absolute_path)
