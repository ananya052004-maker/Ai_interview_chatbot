from agents.Greeting_Agent import greet


def test_greet_returns_welcome_message():
    message = greet()
    assert isinstance(message, str)
    assert "Welcome" in message
