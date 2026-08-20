import typer
from rich.console import Console
from rich.markdown import Markdown

from multi_agents.crew import run_research_crew

app = typer.Typer(add_completion=False, help="CrewAI multi-agent research pipeline")
console = Console()


@app.command()
def research(
    topic: str = typer.Argument(..., help="Topic to research and summarize"),
):
    """Run researcher -> writer -> reviewer pipeline."""

    console.print(f"[bold cyan]Running CrewAI pipeline for:[/bold cyan] {topic}")
    output = run_research_crew(topic)
    console.print(Markdown(output))


if __name__ == "__main__":
    app()
