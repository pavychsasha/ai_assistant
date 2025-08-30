# Python AI Assistant

This project is an **AI assistant** written in Python that uses Google's
Gemini API.\
It includes two main components:

- **AI Assistant** -- powered by `main.py` and `system_prompt.txt`\
- **Calculator App** -- located in the `calculator/` folder. Added for feature tests purposes.

## Setup

1. Install the [uv](https://github.com/astral-sh/uv) package manager.
2. Sync project dependencies:

    ``` bash
    uv sync
    ```

3. Create an `.env` file in the project root and add your Gemini API
    key:

    ``` env
    GEMINI_API_KEY=your_api_key_here
    ```

## Usage

Run the assistant with:

``` bash
uv run main.py "your prompt here"
```

flags:

``` bash
  --verbose - adds verbosity to an output in a runtime
```

This will start the AI assistant using the system prompt defined in
`system_prompt.txt`.

To use the calculator app, explore the `calculator/` folder.
