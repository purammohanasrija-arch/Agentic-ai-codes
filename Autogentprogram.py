
#Autogen with ai agent (groq)
#pip install autogen
import autogen
config_list = [
    {
        "model": "llama-3.3-70b-versatile",
        "api_key": "your_api_key_here",
        "base_url": "https://api.groq.com/openai/v1"
    }
]
assistant = autogen.AssistantAgent(
    name="Assistant",
    llm_config={"config_list": config_list}
)
user_proxy = autogen.UserProxyAgent(
    name="User",
    code_execution_config={
        "use_docker": False
    }
)
#task
task = "Write a python function to calculate the factorial of a number."
#run
user_proxy.initiate_chat(assistant, task)