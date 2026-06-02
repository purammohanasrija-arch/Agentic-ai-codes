
#Gradio with Groq Chat Application
#pip install gradio groq

import gradio as gr
from groq import Groq

Groq_API_KEY = "your_api_key_here"
Client = Groq(api_key=Groq_API_KEY) 
def Chatbot(message, history):
    messages = []
    import json
    #Ai memory of the conversation to store the data in Json file
    Jsonfile = "file.json"
    #read thedata from  the json file
    read=open(Jsonfile,"r")
    data=read.read()
    # Parse the JSON data
    if data:
        history = json.loads(data)
        # update the history with the new message in json file
        history.append({"role": "user", "content": message})  
        history.append({"role": "Ai-reply", "content": ai_reply})    

    for msg in history:
        messages.append(
            {"role": msg["role"] ,
              "content": msg["content"]
              }
              )
    messages.append(
        {
            "role": "user",
            "content": message
        }
    )
    response = Client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )
    ai_reply = response.choices[0].message.content
    return ai_reply
Demo = gr.ChatInterface(
    fn=Chatbot,
    title="Groq AI Chatbot",
    description="Chat with Llama3 using Groq API"
    )
Demo.launch(share=True)