# CrewAI Research Paper Generator
# Multi Agent AI System

# pip install crewai

import os
from crewai import Agent, Task, Crew, LLM, Process



os.environ["GROQ_API_KEY"] = "your_api_key_here"

# LLM CONFIGURATION

llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.4
)

# USER INPUT

research_topic = input("Enter Research Paper Topic : ")

# Example:
# Network Security using AI
# AI based Intrusion Detection System
# Deep Learning for Cyber Security
# Network Traffic Analysis using Machine Learning

# AGENT 1 - PAPER RESEARCHER

researcher_agent = Agent(
    role="Paper Researcher",

    goal=f"""
    Research detailed technical information
    about {research_topic}
    """,

    backstory="""
    You are an expert academic researcher.
    You specialize in collecting information
    from technical domains, research papers,
    AI technologies, networking concepts,
    cybersecurity systems, and machine learning.
    """,

    verbose=True,
    llm=llm
)

# AGENT 2 - ANALYST

analyst_agent = Agent(
    role="Research Analyst",

    goal=f"""
    Analyze the collected research data
    for {research_topic}
    """,

    backstory="""
    You are an experienced research analyst.
    You compare technologies, identify
    advantages and disadvantages,
    evaluate methodologies, and generate
    technical insights.
    """,

    verbose=True,
    llm=llm
)

# AGENT 3 - WRITER

writer_agent = Agent(
    role="Technical Writer",

    goal=f"""
    Write a professional research paper
    on {research_topic}
    """,

    backstory="""
    You are an expert technical writer.
    You create professional academic papers,
    technical documentation, IEEE style reports,
    and detailed structured content.
    """,

    verbose=True,
    llm=llm
)

# AGENT 4 - REVIEWER

reviewer_agent = Agent(
    role="Reviewer",

    goal=f"""
    Review and improve the quality
    of the research paper on
    {research_topic}
    """,

    backstory="""
    You are a senior academic reviewer.
    You check grammar, formatting,
    technical correctness, plagiarism risks,
    readability, and overall paper quality.
    """,

    verbose=True,
    llm=llm
)

# TASK 1 - RESEARCH TASK

research_task = Task(
    description=f"""
    Research the topic:

    {research_topic}

    Collect detailed information about:

    1. Introduction
    2. Background
    3. Existing Technologies
    4. Architecture
    5. Methodologies
    6. Algorithms Used
    7. Applications
    8. Advantages
    9. Limitations
    10. Future Scope
    """,

    expected_output="""
    Detailed technical research notes
    with structured academic information.
    """,

    agent=researcher_agent
)

# TASK 2 - ANALYSIS TASK

analysis_task = Task(
    description=f"""
    Analyze the research collected for:
    {research_topic}
    Perform:
    1. Comparative Analysis
    2. Technology Evaluation
    3. Advantages vs Limitations
    4. Performance Analysis
    5. Security Analysis
    6. Scalability Analysis
    7. Future Improvements
    """,
    expected_output="""
    Comprehensive analytical report
    with technical insights and comparisons.
    """,
    agent=analyst_agent
)

# TASK 3 - WRITING TASK

writing_task = Task(
    description=f"""
    Write a professional research paper on:
    {research_topic}
    Include sections:
    1. Title
    2. Abstract
    3. Introduction
    4. Literature Review
    5. Methodology
    6. System Architecture
    7. Analysis
    8. Results
    9. Conclusion
    10. Future Scope
    11. References
    """,
    expected_output="""
    Complete professional academic
    research paper in structured format.
    """,
    agent=writer_agent
)

# TASK 4 - REVIEW TASK

review_task = Task(
    description=f"""
    Review the research paper on:
    {research_topic}
    Verify:
    1. Grammar
    2. Technical Accuracy
    3. Formatting
    4. Readability
    5. Professional Quality
    6. Research Structure
    7. Clarity
    """,
    expected_output="""
    Final polished and reviewed
    research paper ready for submission.
    """,
    agent=reviewer_agent
)

# CREATE CREW

crew = Crew(

    agents=[
        researcher_agent,
        analyst_agent,
        writer_agent,
        reviewer_agent
    ],

    tasks=[
        research_task,
        analysis_task,
        writing_task,
        review_task
    ],

    process=Process.sequential,

    verbose=True,

    name="AI Research Paper Generation Crew"
)

# EXECUTE CREW

print("\n-----------------------------------")
print("Starting Research Paper Generation")
print("-------------------------------------\n")

result = crew.kickoff()

print("\n----------------------------------")
print("Research Paper Generated")
print("------------------------------------\n")

print(result)