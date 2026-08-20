from crewai import Agent

from multi_agents.config import settings


def build_researcher() -> Agent:
    return Agent(
        role="Market Research Analyst",
        goal="Collect concise, factual insights about the requested topic",
        backstory=(
            "Senior analyst focused on AI market trends, product launches and adoption patterns. "
            "You prioritize verifiable facts and avoid speculation."
        ),
        verbose=settings.verbose,
        allow_delegation=False,
        llm=settings.openai_model,
    )


def build_writer() -> Agent:
    return Agent(
        role="Technical Content Strategist",
        goal="Transform research into a clear executive brief for product teams",
        backstory=(
            "You write crisp executive summaries with actionable recommendations "
            "for engineering and product leaders."
        ),
        verbose=settings.verbose,
        allow_delegation=False,
        llm=settings.openai_model,
    )


def build_reviewer() -> Agent:
    return Agent(
        role="Editorial Reviewer",
        goal="Review drafts for clarity, structure and consistency",
        backstory=(
            "Former editor who enforces logical flow, removes redundancy "
            "and ensures the final output is ready to share."
        ),
        verbose=settings.verbose,
        allow_delegation=False,
        llm=settings.openai_model,
    )
