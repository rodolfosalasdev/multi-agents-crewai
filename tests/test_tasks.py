from multi_agents.tasks.research_pipeline import build_tasks


def test_build_tasks_creates_sequential_pipeline():
    researcher, writer, reviewer, research_task, writing_task, review_task = build_tasks(
        "Edge AI"
    )

    assert researcher.role
    assert writer.role
    assert reviewer.role
    assert "Edge AI" in research_task.description
    assert writing_task.context == [research_task]
    assert review_task.context == [writing_task]
