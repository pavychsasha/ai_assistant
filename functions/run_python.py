import os
import subprocess
from google import genai
from decorators import try_return_exception, print_return


schema_run_python_file = genai.types.FunctionDeclaration(
    name="run_python_file",
    description="Executes python files via subprocess in the specified directory, constrained to the working directory.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "file_path": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The path to the file we would like to execute, relative to the working directory.",
            ),
        },
    ),
)


@print_return
@try_return_exception
def run_python_file(working_directory, file_path, args=[]):
    working_dir_abs_path = os.path.abspath(os.path.join(working_directory))
    absolute_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not absolute_path.startswith(working_dir_abs_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(absolute_path):
        return f'Error: File "{file_path}" not found.'

    if not absolute_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    completed_process = subprocess.run(
        ["python3", file_path] + args,
        timeout=30,
        cwd=working_directory,
        capture_output=True,
    )
    if not completed_process.stdout and not completed_process.stderr:
        return "No output produced."

    res = (
        "STDOUT:\n"
        + completed_process.stdout.decode()
        + "\nSTDERR:"
        + completed_process.stderr.decode()
    )

    if completed_process.returncode != 0:
        res += f"\nProcess exited with code {completed_process.returncode}"

    return res
