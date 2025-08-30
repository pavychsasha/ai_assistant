# Python AI Assistant

This project is an **AI assistant** written in Python that uses Google's
Gemini API.\
It includes two components:

- **AI Assistant**
- **Calculator App** -- located in the `calculator/` folder. Added for testing purposes.

## Setup

1. Install the [uv](https://github.com/astral-sh/uv) package manager.
2. Sync project dependencies:

    ``` bash
    uv sync
    ```

3. Create an `.env` file in the project root and add your [Gemini API
    key](https://gemini-api.apidog.io/):

    ``` env
    GEMINI_API_KEY=your_api_key_here
    ```

## Usage

Run the assistant with:

``` bash
uv run main.py "your prompt here"
```

## flags

``` bash
  --verbose - adds verbosity to an output in a runtime
```

This will start the AI assistant using the system prompt defined in
`system_prompt.txt`.

To use the calculator app, explore the `calculator/` folder.

To add custom project to current AI assistant, \
modify `WORK_DIR` value in the `config.py` file.

---

## Configuration

The behavior of the assistant can be customized by editing `config.py`.

---

## Example Prompts

Here are some example prompts you can try with the assistant:

``` text
List all files in the project directory
```

``` text
Read the contents of calculator/main.py
```

``` text
Fix the bug in main.py that crashes a program when no multiplying odd numbers
```

``` text
Analyze the entire codebase and summarize its structure
```
