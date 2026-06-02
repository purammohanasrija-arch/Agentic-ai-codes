# import streamlit as st
# from graphviz import Digraph

# st.title("LangGraph Workflow Visualization")

# # Create graph
# graph = Digraph()

# graph.node("START")
# graph.node("CHATBOT")
# graph.node("END")

# graph.edge("START", "CHATBOT")
# graph.edge("CHATBOT", "END")

# # Display graph
# st.graphviz_chart(graph)


import streamlit as st
from graphviz import Digraph
import time
import os

from typing import Annotated, TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# =========================================================
# Streamlit Page
# =========================================================

st.set_page_config(
    page_title="LangGraph Simulation",
    layout="wide"
)

st.title("🤖 LangGraph Gemini AI Simulation")

# =========================================================
# Gemini API Key
# =========================================================

api_key = st.text_input(
    "Enter Gemini API Key",
    type="password"
)

if api_key:
    os.environ["GOOGLE_API_KEY"] = api_key

# =========================================================
# Define State
# =========================================================

class State(TypedDict):
    messages: Annotated[list, add_messages]

# =========================================================
# Initialize Gemini Model
# =========================================================

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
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
# Build Workflow
# =========================================================

workflow = StateGraph(State)

workflow.add_node("chatbot", chatbot)

workflow.add_edge(START, "chatbot")
workflow.add_edge("chatbot", END)

app = workflow.compile()

# =========================================================
# Workflow Diagram Function
# =========================================================

def draw_graph(active_node=None):

    graph = Digraph()

    # Node Colors
    start_color = "lightgreen" if active_node == "START" else "white"
    bot_color = "yellow" if active_node == "CHATBOT" else "white"
    end_color = "lightblue" if active_node == "END" else "white"

    # Nodes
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

    # Edges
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

        # -------------------------------------------------
        # START NODE
        # -------------------------------------------------

        status.warning("➡️ Executing START Node")

        graph_placeholder.graphviz_chart(
            draw_graph("START")
        )

        time.sleep(1)

        # -------------------------------------------------
        # CHATBOT NODE
        # -------------------------------------------------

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

        # -------------------------------------------------
        # END NODE
        # -------------------------------------------------

        status.success("✅ Executing END Node")

        graph_placeholder.graphviz_chart(
            draw_graph("END")
        )

        time.sleep(1)

        # =================================================
        # Final Response
        # =================================================

        st.subheader("🤖 AI Response")

        st.success(
            result["messages"][-1].content
        )