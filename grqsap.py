import streamlit as st
from graphviz import Digraph
import time
import os

from typing import Annotated, TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

# =========================================================
# Streamlit Page
# =========================================================

st.set_page_config(
    page_title="LangGraph Groq Simulation",
    layout="wide"
)

st.title("🤖 LangGraph + Groq AI Simulation")

# =========================================================
# GROQ API KEY
# =========================================================

api_key = st.text_input(
    "Enter Groq API Key",
    type="password"
)

if not api_key:
    st.warning("Please Enter Groq API Key")
    st.stop()

os.environ["GROQ_API_KEY"] = api_key

# =========================================================
# Define State
# =========================================================

class State(TypedDict):
    messages: Annotated[list, add_messages]

# =========================================================
# Initialize Groq Model
# =========================================================

llm = ChatGroq(
    groq_api_key=api_key,
    model_name="llama3-8b-8192",
    temperature=0.7
)

# =========================================================
# Chatbot Node
# =========================================================

def chatbot(state: State):

    response = llm.invoke(state["messages"])

    return {
        "messages": [response]
    }

# =========================================================
# Build LangGraph Workflow
# =========================================================

workflow = StateGraph(State)

workflow.add_node("chatbot", chatbot)

workflow.add_edge(START, "chatbot")
workflow.add_edge("chatbot", END)

app = workflow.compile()

# =========================================================
# Graph Visualization Function
# =========================================================

def draw_graph(active_node=None):

    graph = Digraph()

    start_color = "lightgreen" if active_node == "START" else "white"
    bot_color = "yellow" if active_node == "CHATBOT" else "white"
    end_color = "lightblue" if active_node == "END" else "white"

    graph.node(
        "START",
        style="filled",
        fillcolor=start_color,
        shape="circle"
    )

    graph.node(
        "CHATBOT",
        style="filled",
        fillcolor=bot_color,
        shape="box"
    )

    graph.node(
        "END",
        style="filled",
        fillcolor=end_color,
        shape="doublecircle"
    )

    graph.edge("START", "CHATBOT")
    graph.edge("CHATBOT", "END")

    return graph

# =========================================================
# Initial Workflow Display
# =========================================================

st.subheader("📊 Workflow Simulation")

graph_placeholder = st.empty()

graph_placeholder.graphviz_chart(
    draw_graph()
)

# =========================================================
# User Input
# =========================================================

user_input = st.text_input("Ask Something")

# =========================================================
# Run Simulation
# =========================================================

if st.button("Run Simulation"):

    if user_input:

        status = st.empty()

        # START NODE
        status.warning("➡️ Executing START Node")

        graph_placeholder.graphviz_chart(
            draw_graph("START")
        )

        time.sleep(1)

        # CHATBOT NODE
        status.warning("⚡ Executing CHATBOT Node")

        graph_placeholder.graphviz_chart(
            draw_graph("CHATBOT")
        )

        input_state = {
            "messages": [
                HumanMessage(content=user_input)
            ]
        }

        result = app.invoke(input_state)

        time.sleep(1)

        # END NODE
        status.success("✅ Executing END Node")

        graph_placeholder.graphviz_chart(
            draw_graph("END")
        )

        time.sleep(1)

        # Final AI Response
        st.subheader("🤖 AI Response")

        st.success(
            result["messages"][-1].content
        )