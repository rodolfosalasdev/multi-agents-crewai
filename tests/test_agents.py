from multi_agents.agents.roles import build_researcher, build_reviewer, build_writer


def test_agents_have_expected_roles():
    researcher = build_researcher()
    writer = build_writer()
    reviewer = build_reviewer()

    assert "Research" in researcher.role
    assert "Content" in writer.role
    assert "Reviewer" in reviewer.role


def test_agents_use_configured_model():
    researcher = build_researcher()
    assert researcher.llm == "gpt-4o-mini"
