from functions.get_files_info import schema_files_info
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_file
from functions.get_file_content import schema_get_file_content

from google import genai

available_functions = genai.types.Tool(
    function_declarations=[
        schema_files_info,
        schema_run_python_file,
        schema_write_file,
        schema_get_file_content,
    ]
)
