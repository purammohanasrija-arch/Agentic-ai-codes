from groq import Groq

class AIGROQAgent:
    def __init__(self, api_key, model_name="llama-3.3-70b-versatile"):
        
        # Initialize Groq Client
        self.client = Groq(api_key=api_key)
        self.model_name = model_name

    # Generate AI Response
    def generate_response(self, prompt):

        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=1024
        )

        return response.choices[0].message.content

    # Agent Task Execution
    def execute_task(self, task_description):

        task_prompt = f"""
        You are an autonomous AI Agent.

        Task:
        {task_description}

        Please solve this task step-by-step.
        """

        return self.generate_response(task_prompt)

    # Learning / Reflection
    def learn_from_experience(self, experience):

        learning_prompt = f"""
        Analyze the following experience and provide insights,
        improvements, and lessons learned.

        Experience:
        {experience}
        """

        return self.generate_response(learning_prompt)


# Main Program
if __name__ == "__main__":

     API_KEY = "your_api_key_here"

    agent = AIGROQAgent(API_KEY)

    # Simple Prompt
    prompt = "What is Agentic AI?"

    print("\n=== Prompt Response ===")
    print(agent.generate_response(prompt))

    # Execute Task
    task = "Plan a 3-day AI workshop for beginners."

    print("\n=== Task Execution ===")
    print(agent.execute_task(task))

    # Learn From Experience
    experience = "Students enjoyed hands-on AI demos but struggled with Python setup."

    print("\n=== Learning Response ===")
    print(agent.learn_from_experience(experience))