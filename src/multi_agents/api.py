from pydantic import BaseModel, Field
from fastapi import FastAPI

from multi_agents.config import settings
from multi_agents.crew import run_research_crew

app = FastAPI(title="Multi Agents CrewAI API", version="0.1.0")


class ResearchRequest(BaseModel):
    topic: str = Field(min_length=1, max_length=8000)


class ResearchResponse(BaseModel):
    topic: str
    result: str
    model: str


@app.get("/health")
def health():
    return {"status": "ok", "service": "multi-agents-crewai"}


@app.post("/research", response_model=ResearchResponse)
def research(request: ResearchRequest):
    result = run_research_crew(request.topic)
    return ResearchResponse(
        topic=request.topic,
        result=result,
        model=settings.openai_model,
    )
