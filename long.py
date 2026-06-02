# 
# Install Required Packages
# pip install langgraph langchain-openai
import os
from typing import Annotated, TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# =========================================================
# 1. Set Gemini API Key
# =========================================================

# Windows CMD
# set GOOGLE_API_KEY="gsk_xxxxxxxxx"

# PowerShell
# $env:GOOGLE_API_KEY="your_api_key"

# Python (Optional)
# os.environ["GOOGLE_API_KEY"] = "your_api_key"

# =========================================================
# 2. Define State
# =========================================================

class State(TypedDict):
    messages: Annotated[list, add_messages]

# =========================================================
# 3. Initialize Gemini Model
# =========================================================

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

# =========================================================
# 4. Create Chatbot Node
# =========================================================

def chatbot(state: State):

    response = llm.invoke(state["messages"])

    return {
        "messages": [response]
    }

# =========================================================
# 5. Build LangGraph Workflow
# =========================================================

workflow = StateGraph(State)

workflow.add_node("chatbot", chatbot)

workflow.add_edge(START, "chatbot")
workflow.add_edge("chatbot", END)

# Compile Graph
app = workflow.compile()

# =========================================================
# 6. Run Chatbot
# =========================================================

while True:

    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    input_state = {
        "messages": [
            HumanMessage(content=user_input)
        ]
    }

    result = app.invoke(input_state)

    print("\nAI:")
    print(result["messages"][-1].content)