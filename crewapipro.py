from crewai import Agent, Task, Crew, Process

# 1. Define Agents
pm_agent = Agent(
    role="Product Manager",
    goal="Create clear, secure software specifications",
    backstory="Expert in system architecture and security protocols.",
    verbose=True
)
dev_agent = Agent(
    role="Senior Developer",
    goal="Write clean, performant, and secure Python code",
    backstory="An elite software engineer specializing in FastAPI frameworks.",
    verbose=True
)

# 2. Define Tasks with explicit delegation chain
pm_task = Task(
    description="Analyze JWT requirements for FastAPI.",
    expected_output="A markdown implementation blueprint.",
    agent=pm_agent
)
dev_task = Task(
    description="Implement the JWT middleware based on the PM's blueprint.",
    expected_output="Working Python code file.",
    agent=dev_agent
)

# 3. Coordinate via a Crew
software_crew = Crew(
    agents=[pm_agent, dev_agent],
    tasks=[pm_task, dev_task],
    process=Process.sequential # Task 1 flows directly into Task 2
)
software_crew.kickoff()