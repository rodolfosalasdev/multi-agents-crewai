from multi_agents import crew


def test_run_research_crew_delegates_to_crew_kickoff(mocker):
    mock_crew = mocker.Mock()
    mock_crew.kickoff.return_value = "# Final Brief\n\nMock output"
    mocker.patch("multi_agents.crew.Crew", return_value=mock_crew)
    mocker.patch("multi_agents.crew.build_tasks", return_value=(None, None, None, None, None, None))

    output = crew.run_research_crew("AI agents in customer support")

    assert "Mock output" in output
    mock_crew.kickoff.assert_called_once_with(inputs={"topic": "AI agents in customer support"})
