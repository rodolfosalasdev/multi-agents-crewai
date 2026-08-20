from crewai import Task

from multi_agents.agents.roles import build_researcher, build_reviewer, build_writer


def build_tasks(topic: str) -> tuple:
    researcher = build_researcher()
    writer = build_writer()
    reviewer = build_reviewer()

    research_task = Task(
        description=(
            f"Research the topic '{topic}'. "
            "Produce 5 bullet points with trends, risks and opportunities. "
            "Keep each bullet factual and specific."
        ),
        expected_output="Markdown list with 5 evidence-based bullet points.",
        agent=researcher,
    )

    writing_task = Task(
        description=(
            "Using the research output, write an executive brief with: "
            "1) Context, 2) Key findings, 3) Recommendations, 4) Next steps."
        ),
        expected_output="Executive brief in Markdown (~400 words).",
        agent=writer,
        context=[research_task],
    )

    review_task = Task(
        description=(
            "Review the executive brief. Improve clarity and structure without changing facts. "
            "Return the final polished version."
        ),
        expected_output="Final polished executive brief in Markdown.",
        agent=reviewer,
        context=[writing_task],
    )

    return researcher, writer, reviewer, research_task, writing_task, review_task
