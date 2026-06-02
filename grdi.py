# import gradio as gr

# with gr.Blocks() as demo:

#     gr.Markdown("# AI Application")

#     input_text = gr.Textbox()

#     output_text = gr.Textbox()

#     btn = gr.Button("Submit")

#     btn.click(
#         fn=lambda x: x.upper(),
#         inputs=input_text,
#         outputs=output_text
#     )

# demo.launch(share=True)

# import gradio as gr
# import ollama

# conversation_memory = []

# # -----------------------------------
# # Chat Function
# # -----------------------------------
# def chat_with_ollama(message, history):

#     global conversation_memory

#     conversation_memory.append(
#         {
#             "role": "user",
#             "content": message
#         }
#     )

#     response = ""

#     stream = ollama.chat(
#         model="AI-CRUES",
#         messages=conversation_memory,
#         stream=True
#     )

#     for chunk in stream:

#         content = chunk["message"]["content"]

#         response += content

#         yield response

#     conversation_memory.append(
#         {
#             "role": "assistant",
#             "content": response
#         }
#     )

# # -----------------------------------
# # Gradio Chat UI
# # -----------------------------------
# demo = gr.ChatInterface(
#     fn=chat_with_ollama,
#     title="🤖 Ollama AI Chatbot",
#     description="Chat with Ollama Local LLM"
# )

# # -----------------------------------
# # Launch
# # -----------------------------------
# # demo.launch()




# # -----------------------------------
# # Launch App
# # -----------------------------------
# demo.launch(share=True)


# import gradio as gr
# from groq import Groq

# # --------------------------------
# # Groq API Key
# # --------------------------------
# GROQ_API_KEY = """your_api_key_here"""


# # --------------------------------
# # Initialize Groq Client
# # --------------------------------
# client = Groq(api_key=GROQ_API_KEY)

# # --------------------------------
# # Chat Function
# # --------------------------------
# def chatbot(message, history):

#     messages = []

#     # Convert Gradio History
#     for msg in history:

#         messages.append(
#             {
#                 "role": msg["role"],
#                 "content": msg["content"]
#             }
#         )

#     # Add Current User Message
#     messages.append(
#         {
#             "role": "user",
#             "content": message
#         }
#     )

#     # Generate AI Response
#     response = client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=messages
#     )

#     ai_reply = response.choices[0].message.content

#     return ai_reply

# # --------------------------------
# # Create Chat Interface
# # --------------------------------
# demo = gr.ChatInterface(
#     fn=chatbot,
#     title="🤖 Groq AI Chatbot",
#     description="Chat with Llama3 using Groq API"
# )

# # --------------------------------
# # Launch App
# # --------------------------------

# demo.launch(share=True)




from os import pipe
from diffusers import StableDiffusionPipeline
import torch
m_id = "sd-legacy/stable-diffusion-v1-5"
pipe=StableDiffusionPipeline.from_pretrained(m_id)
pipe=pipe.to("cuda") #cpu

prompt = "an astronut riding a horse in the moon"
image =pipe(prompt).images[0]
display(image)



from transformers import pipeline

vqa_pipeline = pipeline('visual-question-answering') #visual q and a
image = r'/content/download.jfif'
question = input('Enter a question to ask about image: ')
result = vqa_pipeline(image, question)
print(result)




classifier = pipeline('sentiment-analysis')
text = "I love this product! It's amazing and works perfectly."
result = classifier(text)
print(f"Sentiment: {result}")





from transformers import pipeline
classifier = pipeline("sentiment-analysis")
prompt = "I love the Lenovo ThinkPad laptop product. It's amazing and working perfectly."
result = classifier(prompt)
print(result)
