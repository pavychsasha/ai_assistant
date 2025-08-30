import os
import unittest

import config

from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python import run_python_file


class TestFilesInfo(unittest.TestCase):
    def test_valid_calculator_case(self):
        res = get_files_info("calculator", ".")

        self.assertIn("tests.py", res)
        self.assertIn("file_size", res)
        self.assertIn("is_dir", res)
        self.assertIn("is_dir=True", res)
        self.assertIn("is_dir=False", res)

    def test_valid_sub_directory_calculator_returns_expected(self):
        res = get_files_info("calculator", "pkg")
        self.assertIn("calculator.py", res)
        self.assertIn("render.py", res)

    def test_ivalid_directory_path_returns_expected(self):
        res = get_files_info("calculator", "/bin")
        expected = (
            'Error: Cannot list "/bin" as it is outside the permitted working directory'
        )
        self.assertEqual(expected, res)

    def test_outside_directory_path_returns_expected(self):
        res = get_files_info("calculator", "../")
        expected = (
            'Error: Cannot list "../" as it is outside the permitted working directory'
        )
        self.assertEqual(expected, res)


class TestFileContent(unittest.TestCase):
    def test_valid_directory_path_returns_expected(self):
        res = get_file_content("calculator", "main.py")
        assert res
        self.assertIn("\n", res)

        res = get_file_content("calculator", "pkg/calculator.py")
        assert res
        self.assertIn("\n", res)

    def test_invalid_direcory_returns_expected(self):
        res = get_file_content("calculator", "/bin/cat")
        self.assertEqual(
            'Error: Cannot read "/bin/cat" as it is outside the permitted working directory',
            res,
        )

        res = get_file_content("calculator", "pkg/does_not_exist.py")
        self.assertEqual(
            'Error: File not found or is not a regular file: "pkg/does_not_exist.py"',
            res,
        )


class TestWriteFile(unittest.TestCase):
    def test_write_creates_files(self):
        res = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        self.assertEqual(
            res, 'Successfully wrote to "lorem.txt" (28 characters written)'
        )

        res = write_file(
            "calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"
        )
        self.assertEqual(
            res, 'Successfully wrote to "pkg/morelorem.txt" (26 characters written)'
        )

        # cleanup
        os.remove(os.path.abspath(os.path.join("calculator", "lorem.txt")))
        os.remove(os.path.abspath(os.path.join("calculator", "pkg/morelorem.txt")))

    def test_invalid_gile_create(self):
        res = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        self.assertEqual(
            res,
            'Error: Cannot write to "/tmp/temp.txt" as it is outside the permitted working directory',
        )


class TestRunPython(unittest.TestCase):
    def test_run_returns_expected(self):
        res = run_python_file("calculator", "main.py")
        self.assertEqual(
            res,
            'STDOUT:\nCalculator App\nUsage: python main.py "<expression>"\nExample: python main.py "3 + 5"\n\nSTDERR:',
        )
        res = run_python_file("calculator", "main.py", ["3 + 5"])
        self.assertEqual(
            res,
            "STDOUT:\n┌─────────┐\n│  3 + 5  │\n│         │\n│  =      │\n│         │\n│  8      │\n└─────────┘\n\nSTDERR:",
        )

        res = run_python_file("calculator", "tests.py")
        self.assertEqual(res, "No output produced.")
        res = run_python_file("calculator", "../main.py")
        self.assertEqual(
            res,
            'Error: Cannot execute "../main.py" as it is outside the permitted working directory',
        )
        res = run_python_file("calculator", "nonexistent.py")
        self.assertEqual(res, 'Error: File "nonexistent.py" not found.')


if __name__ == "__main__":
    config.VERBOSE = True
    unittest.main()
