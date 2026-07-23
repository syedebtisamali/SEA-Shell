# SEA Shell

SEA Shell is a lightweight Python command-line assistant that turns plain-language requests into shell guidance and can also execute commands directly when you prefix them with `~`.

## Features

- Natural language to CLI answers through the Cohere API
- Direct command execution with the `~` prefix
- Session-level chat context for follow-up questions

## Requirements

- Python 3.9 or newer
- A Cohere API key

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies with `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and set `COHERE_API_KEY`.

Example:

```bash
git clone https://github.com/yourusername/sea-shell.git
cd sea-shell
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Usage

Run the shell with:

```bash
python "SEA SHELL/SEA Shell.py"
```

Inside the shell:

- Type a natural-language request like `how do I check disk usage?`
- Type a command with `~` in front of it, such as `~ls -la`
- Type `exit` or `quit` to leave

## Configuration

Set your Cohere key as an environment variable before launching:

```bash
export COHERE_API_KEY="your-cohere-api-key"
```

If you use a `.env` file, keep it out of version control. The included `.gitignore` already excludes it.

## Security Note

The `~` execution path uses `subprocess.run(..., shell=True)`. Only run commands you trust.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
