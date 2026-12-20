import requests

url="http://localhost:11434/api/chat"

messages=[

    {
        "role":"system",
        "content":"You are a helpful Python tutor. Explain concepts only with examples."
    }
]

print("AI Chatbot is Started!")
print("Type exit to stop.\n")

while True:
    question=input("You: ")

    if question.lower()=="exit":
        print("Chat ended!")
        break

    messages.append({
        "role":"user",
        "content":question
    })


    data={
        "model":"llama3.2:1b",
        "messages":messages,
        "stream":False
    }

    try :
        response=requests.post(url,json=data,timeout=120)
        response.raise_for_status
        result=response.json()

        answer=result["message"]["content"]

        print("\nAI :",answer,"\n")

        messages.append({
            "role":"assistant",
            "content":answer
        })
        

    except requests.exceptions.RequestException as error:
        print("API ERROR:", error)

        messages.pop()