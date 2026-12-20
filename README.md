# LLM Learning

A simple command-line chatbot written in Python. It sends user prompts to a locally running Ollama server and prints the generated response. The AI retains the current conversation history, allowing it to reference earlier messages during the session.

## Features

- Interactive terminal chat
- Uses the Ollama chat API
- Sends requests to `llama3.2:1b`
- Remembers user and assistant messages throughout the active chat session
- Uses a system prompt that presents the AI as a helpful Python tutor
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
python chatbot.py
```

Enter a message at the `You:` prompt. Type `exit` to end the session.

## Conversation History

The chatbot stores the system prompt and the complete sequence of user and assistant messages in memory. Each request sends this history to Ollama, so the AI can use earlier context in the conversation.

History lasts only until the program exits or is restarted. It is not saved to a file or database.

## Configuration

The application uses these values in `chatbot.py`:

- Ollama API URL: `http://localhost:11434/api/chat`
- Model: `llama3.2:1b`
- Streaming: disabled
- API request timeout: 120 seconds
- System role: helpful Python tutor that explains concepts with examples

To use another Ollama model, change the `model` value in `chatbot.py`. To change the AI behavior or context, update the system message in `chatbot.py`.
