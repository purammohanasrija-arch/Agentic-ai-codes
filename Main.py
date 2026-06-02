# #Streamlit
# # pip install streamlit

# import streamlit as st

# st.title("AI Agent with Groq ")
# st.header("Welcome to the AI Agent powered by Groq!")
# st.subheader("Capabilities")
# st.write("This is a simple Streamlit app that demonstrates the use of an AI agent powered by Groq. The agent can generate responses, execute tasks, and learn from experiences.")   
# st.text("To get started, simply enter a prompt in the text box below and click the 'Generate Response' button. The AI agent will process your input and provide a response based on its capabilities.")
# st.markdown("### Example Prompts:")
# st.markdown("- **General Query:** What is the capital of France?")
# st.header("Try it out!")
# user_input = st.text_input("Enter your name here:")
# st.write(f"Hello, {user_input}! Welcome to the AI Agent with Groq. Feel free to ask any questions or give commands to see how the agent responds.") 
# number_input = st.number_input("Enter a number to see its square:", min_value=0, max_value=100, step=1)
# if number_input:
#     st.write(f"The square of {number_input} is {number_input ** 2}.")
# user_password = st.text_input("Enter a password:", type="password")
# if user_password:
#     st.write("Password received. Your password is secure with us!")
# gender = st. radio("Select your gender",
#                    ["Male","Female"])
# st.write(f"You selected: {gender}") 
# agreement = st.checkbox("I agree to the terms and conditions.")
# if agreement:
#     st.write("Thank you for agreeing to the terms and conditions. You can now proceed with using the AI agent.")
# if st.button("Submit"):
#     st.write("Generating response...")
#streamlit with ollama chat completion appication
import streamlit as st
import ollama
st.title("🤖 Ollama AI Chatbot")
st.set_page_config(
    page_title="Ollama AI Chatbot",
    page_icon="🤖",
    loyout="centered")
st.write("Chat with Llama3 using Ollama API")
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
prompt = st.chat_input("Ask Anything...")
if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        stream = ollama.chat(
            model="llama3.2",
            messages=st.session_state.messages,
            stream=True
        )
        for chunk in stream:
            content = chunk["message"]["content"]
            full_response += content
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": full_response
        }
    )


































# streamlit with groq chat completion appication

# import streamlit as st
# from groq import Groq

# # -----------------------------
# # Configure Streamlit Page
# # -----------------------------
# st.set_page_config(
#     page_title="Groq AI Chatbot",
#     page_icon="🤖",
#     layout="centered"
# )

# st.title("🤖 Groq AI Chatbot")
# st.write("Chat with Llama3 using Groq API")

# # -----------------------------
# # Enter API Key
# # -----------------------------
# api_key = st.text_input(
#     "Enter Groq API Key",
#     type="password"
# )

# # -----------------------------
# # Initialize Chat Memory
# # -----------------------------
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # -----------------------------
# # Display Previous Messages
# # -----------------------------
# for msg in st.session_state.messages:
#     with st.chat_message(msg["role"]):
#         st.markdown(msg["content"])

# # -----------------------------
# # User Input
# # -----------------------------
# user_input = st.chat_input("Type your message...")

# if user_input and api_key:

#     # Show User Message
#     with st.chat_message("user"):
#         st.markdown(user_input)

#     # Store User Message
#     st.session_state.messages.append(
#         {
#             "role": "user",
#             "content": user_input
#         }
#     )

#     # -----------------------------
#     # Connect to Groq
#     # -----------------------------
#     client = Groq(api_key=api_key)

#     # -----------------------------
#     # Generate AI Response
#     # -----------------------------
#     response = client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=st.session_state.messages
#     )

#     ai_reply = response.choices[0].message.content

#     # -----------------------------
#     # Show AI Response
#     # -----------------------------
#     with st.chat_message("assistant"):
#         st.markdown(ai_reply)

#     # Store AI Response
#     st.session_state.messages.append(
#         {
#             "role": "assistant",
#             "content": ai_reply
#         }
#     )

# # -----------------------------
# # Warning Message
# # -----------------------------
# if not api_key:
#     st.warning("Please enter your Groq API Key")

# streamlit with ollama chat completion appication

# import streamlit as st
# import ollama

# # -----------------------------------
# # Streamlit Page Settings
# # -----------------------------------
# st.set_page_config(
#     page_title="Ollama AI Chatbot",
#     page_icon="🤖",
#     layout="centered"
# )

# st.title("🤖 Ollama AI Chatbot")

# # -----------------------------------
# # Session Memory
# # -----------------------------------
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # -----------------------------------
# # Display Previous Chat
# # -----------------------------------
# for msg in st.session_state.messages:

#     with st.chat_message(msg["role"]):
#         st.markdown(msg["content"])

# # -----------------------------------
# # User Input
# # -----------------------------------
# prompt = st.chat_input("Ask Anything...")

# if prompt:

#     # Show User Message
#     with st.chat_message("user"):
#         st.markdown(prompt)

#     # Store User Message
#     st.session_state.messages.append(
#         {
#             "role": "user",
#             "content": prompt
#         }
#     )

#     # -----------------------------------
#     # AI Response Area
#     # -----------------------------------
#     with st.chat_message("assistant"):

#         message_placeholder = st.empty()

#         full_response = ""

#         # Stream Response from Ollama
#         stream = ollama.chat(
#             model="AI-CRUES",
#             messages=st.session_state.messages,
#             stream=True
#         )

#         for chunk in stream:

#             content = chunk["message"]["content"]

#             full_response += content

#             # Live Streaming Effect
#             message_placeholder.markdown(full_response + "▌")

#         # Final Response
#         message_placeholder.markdown(full_response)

#     # Store Assistant Response
#     st.session_state.messages.append(
#         {
#             "role": "assistant",
#             "content": full_response
#         }
#     )



















