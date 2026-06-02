import autogen

# 1. Configure agents
# config_list = [{"model": "gpt-4-turbo", "api_key": "your-key"}]


config_list = [
    {
        "model": "llama-3.3-70b-versatile",
        "api_key": "your_api_key_here",
        "base_url": "https://api.groq.com/openai/v1"
    }
]


pm = autogen.AssistantAgent(
    name="Product_Manager",
    system_message="You draft specifications. Conclude with 'NEXT: Developer' when done.",
    llm_config={"config_list": config_list},
)
developer = autogen.AssistantAgent(
    name="Developer",
    system_message="You write Python code based on specs. If code fails, rewrite it.",
    llm_config={"config_list": config_list},
)
user_proxy = autogen.UserProxyAgent(
    name="User",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=5,
    code_execution_config={
        "use_docker": False
    }
)

# 2. Coordinate dynamically via Group Chat
groupchat = autogen.GroupChat(agents=[user_proxy, pm, developer], messages=[], max_round=12)
manager = autogen.GroupChatManager(groupchat=groupchat, llm_config={"config_list": config_list})

# 3. Kickoff conversational workflow
user_proxy.initiate_chat(
    manager,
    message="Add a JWT authentication middleware to our FlaskAPI application."
)