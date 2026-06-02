# pip install groq
# pip install sentence-transformers
# pip install faiss-cpu
# pip install chromadb
# pip install numpy
# pip install langchain


import os
 
# from groq import Groq
# api_key = "your_api_key_here"
# Client = Groq(api_key = api_key)
# while True:
#     prompt = input("Enter your prompt: ")
#     if prompt.lower() == "exit":
#         print("Exiting the chat.")
#         break
#     response = Client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=[
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ],
#         temperature=0.7,
#         max_tokens=1024
#     )
#     print("AI Response:", response.choices[0].message.content)


# from sentence_transformers import SentenceTransformer

# # Load embedding model
# model = SentenceTransformer(
#     'all-MiniLM-L6-v2'
# )

# texts = [
#     "Artificial Intelligence",
#     "Machine Learning",
#     "Deep Learning"
# ]

# embeddings = model.encode(texts)

# print(embeddings.shape)

# print(embeddings)

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer(
    'all-MiniLM-L6-v2'
)

sentences = [
    "AI helps doctors",
    "Artificial intelligence assists hospitals",
    "Football match today"
]

embeddings = model.encode(sentences)

similarity = cosine_similarity(
    [embeddings[0]],
    embeddings[1:]
)

print(similarity)