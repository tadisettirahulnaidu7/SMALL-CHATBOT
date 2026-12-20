
import requests

url = "http://localhost:11434/api/chat"

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    data = {
        "model": "llama3.2:1b",
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "stream": False
    }

    try:
        response = requests.post(url, json=data)
        response.raise_for_status()

        result = response.json()

        print("\nAI:", result["message"]["content"])

    except requests.exceptions.RequestException as error:
        print("API Error:", error)
