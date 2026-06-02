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

user_proxy.initiate_chat(
    assistant,
    message="Explain multi-agent systems"
)