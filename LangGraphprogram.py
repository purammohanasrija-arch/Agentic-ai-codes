#Graph Viz
# Digraph 
# pip install graphviz

import streamlit as st
from graphviz import Digraph
def create_graph():
    graph = Digraph()
    graph.node('A', 'Node A')
    graph.node('B', 'Node B')
    graph.node('C', 'Node C')
    graph.edge('A', 'B', label='Edge A-B')
    graph.edge('B', 'C', label='Edge B-C')
    graph.edge('A', 'C', label='Edge A-C')
    return graph
def main():
    st.title("Graph Visualization with Graphviz")
    graph = create_graph()
    st.graphviz_chart(graph)
if __name__ == "__main__":
    main()
# python -m streamlit run LangGraphprogram.py