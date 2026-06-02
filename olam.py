import ollama
# from langchain.llms import Ollama

# olama= Ollama(base_url="http://localhost:11434", model='llama3.2')

# print(olama("what is python oops?"))
import ollama
from langchain_community.llms import Ollama

# Create Ollama LLM object
ollama_llm = Ollama(
    base_url="http://localhost:11434",
    model="llama3.2"
)
# Generate response
response = ollama_llm.invoke("What is Python OOPS?")

print(response)