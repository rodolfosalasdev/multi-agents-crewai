from crewai import Crew, Process

from multi_agents.tasks.research_pipeline import build_tasks


def run_research_crew(topic: str) -> str:
    researcher, writer, reviewer, research_task, writing_task, review_task = build_tasks(
        topic
    )

    crew = Crew(
        agents=[researcher, writer, reviewer],
        tasks=[research_task, writing_task, review_task],
        process=Process.sequential,
        verbose=True,
    )

    result = crew.kickoff(inputs={"topic": topic})
    return str(result)
