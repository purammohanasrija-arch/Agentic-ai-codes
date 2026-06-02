#Streamlit and Groq Chat Application

#pip install streamlit==1.57.0
#pip install groq==1.2.0
#python version is 3.13.5
import streamlit as st
from groq import Groq
st.title("🤖 Groq AI Chatbot Application")
st.set_page_config(
    page_title="Groq AI Chatbot",
    page_icon="🤖",
    layout="centered"
)
st.write("Chat with Llama3 using Groq API")
api_key = ""
if "messages" not in st.session_state:
    st.session_state.messages = []
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
user_input = st.chat_input("Type your message...")
if user_input and api_key:
    # Show User Message
    with st.chat_message("user"):
        st.markdown(user_input)
    # Store User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.messages
    )
    ai_reply = response.choices[0].message.content
    with st.chat_message("assistant"):
        st.markdown(ai_reply)
    # Store AI Response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )
if not api_key:
    st.warning("Please enter your Groq API Key")