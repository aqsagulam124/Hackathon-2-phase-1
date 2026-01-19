# Quickstart for In-Memory Python Console Todo App (Phase I)

**Date**: 2026-01-16
**Input**: `plan.md`

## Setup

1.  **Install Python**: Ensure you have Python 3.13+ installed.
2.  **Install `uv`**: If you don't have `uv`, install it with `pip`:
    ```bash
    pip install uv
    ```
3.  **Create a virtual environment**:
    ```bash
    uv venv
    ```
4.  **Activate the virtual environment**:
    -   On Windows:
        ```bash
        .venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```
5.  **Install dependencies**:
    ```bash
    uv pip install -r requirements.txt
    ```
    *(Note: The `requirements.txt` file will be created in a later step).*

## Running the Application

Once the setup is complete, you can run the application from the root of the project:

```bash
python -m src.cli.main
```

The application will then present you with a list of commands to manage your todo list.
