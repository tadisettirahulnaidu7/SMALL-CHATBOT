# LLM Learning

A simple command-line chatbot written in Python. It sends user prompts to a locally running Ollama server and prints the generated response.

## Features

- Interactive terminal chat
- Uses the Ollama chat API
- Sends requests to `llama3.2:1b`
- Provides a simple `exit` command to stop the chat
- Displays API errors in the terminal

## Prerequisites

- Python 3
- [Ollama](https://ollama.com/) running on the local machine
- The `llama3.2:1b` model
- The Python `requests` package

## Setup

1. Install and start Ollama.

2. Download the model:

   ```bash
   ollama pull llama3.2:1b
   ```

3. Install the required Python package:

   ```bash
   pip install requests
   ```

## Run the Chatbot

From the project directory, run:

```bash
python main.py
```

Enter a message at the `You:` prompt. Type `exit` to end the session.

## Configuration

The application uses these values in `main.py`:

- Ollama API URL: `http://localhost:11434/api/chat`
- Model: `llama3.2:1b`
- Streaming: disabled

To use another Ollama model, change the `model` value in `main.py`.
