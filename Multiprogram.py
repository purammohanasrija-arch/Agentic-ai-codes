#Crewai With multi agent with llm
#pip install crewai

import os
from crewai import Agent, Task, Crew, LLM, Process

#gemeni ai api key
# GEMINI_API_KEY = ""
 
os.environ["GROQ_API_KEY"] = "your_api_key_here"

#Groq Ai LLM 
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.4
)

# user input for the task
#Agent 1 Event Planner

plannerAgent1 = Agent(
    role="Event Planner",
    goal="Plan a birthday party for a 10 year old child",
    backstory="You are an experienced event planner specializing in children's parties. You have a knack for creating fun and memorable events that cater to the interests of young children. Your expertise includes selecting themes, organizing activities, and coordinating with vendors to ensure a seamless experience.",
    verbose=True,
    llm=llm
)
#agent 2  Budget Manager
budgetAgent2 = Agent(
    role="Budget Manager",
    goal="Manage the budget for the birthday party and ensure all expenses are within the allocated amount.",
    backstory="You are a meticulous budget manager with a strong background in financial planning. Your expertise lies in creating detailed budgets, tracking expenses, and finding cost-effective solutions without compromising on quality. You have experience working with event planners to ensure that all aspects of an event stay within budget.",
    verbose=True,
    llm=llm
)
# Agent3 Risk Analyzer
riskAgent3 = Agent(
    role="Risk Analyzer",
    goal="Find the Possible event Problems and Identify potential risks and challenges associated with the birthday party and provide strategies to mitigate them.",
    backstory="Expert in Risk Managements and  You are a proactive risk analyst with a keen eye for identifying potential issues before they arise. Your expertise includes assessing various aspects of event planning, such as logistics, safety, and vendor reliability. You work closely with event planners to develop contingency plans and ensure that any potential risks are effectively managed.",
    verbose=True,
    llm=llm

)

event_name = "Superhero Birthday Bash"
guests = 200
date = "2026-12-15"
budget = 50000
venue = "Local Community Center"

PlanningTask1 = Task(
    description=f"""
Plan event  :
{event_name}

Guests: {guests}
Date: {date}
Venue: {venue}
budget: {budget}

Give :
1. Theme suggestions
2. Activity ideas
3. Food recommendations
4. venue decoration ideas
    """,
expected_output="Simple and creative event plan with theme, activities, food, and decoration ideas.",
agent=plannerAgent1
)

budget_task2 = Task(
    description=f"""
    Budget: {budget}
    Check if budget is sufficient for the planned event and provide recommendations for cost-saving measures if necessary.
    Manage the budget for the event:
1. Create a detailed budget breakdown for the event, including all expected expenses such as venue rental, catering, decorations, entertainment, and any other relevant costs.
2. Track expenses and ensure that all costs are within the allocated budget.
3. Provide recommendations for cost-saving measures if the budget is exceeded, such as suggesting alternative vendors
""",
expected_output="Detailed budget breakdown and recommendations for cost-saving measures if necessary.",
agent=budgetAgent2
)
risk_task3 = Task(
    description=f"""
    Analyze Event Risks:
    Identify potential risks and challenges associated with the birthday party and provide strategies to mitigate them.
    Find the Possible event Problems:
1. Assess the logistics of the event, including transportation, parking, and accessibility for guests.
2. Evaluate the safety measures in place, such as crowd control, emergency exits, and first
3. weather contingencies if the event is outdoors.
4. crowd management and vendor reliability.
5. food Shortages and other supply chain issues.
6. Provide recommendations for mitigating identified risks, such as developing contingency plans, securing additional resources, or adjusting the event plan to minimize potential issues.
    """,
    expected_output="Comprehensive risk analysis with identified risks and strategies for mitigation.",
    agent=riskAgent3
)
#crew pipline
crew = Crew(
    agents=[plannerAgent1,budgetAgent2,riskAgent3], 
    tasks=[PlanningTask1, budget_task2, risk_task3],
    name="Birthday Party Planning Crew",
    process= Process.sequential,
    verbose=True
)
#run the crew crew.run() or crew.kickoff()
print("Starting the crew...")
results = crew.kickoff()
print("Crew completed. Results:")
print(results)

