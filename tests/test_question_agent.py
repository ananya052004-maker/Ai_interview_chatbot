from unittest.mock import patch

from agents import Question_Agent
from tests.helpers import fake_completion


def _run_with_model_output(content, domain="python"):
    with patch.object(
        Question_Agent.client.chat.completions,
        "create",
        return_value=fake_completion(content),
    ) as mock_create:
        questions = Question_Agent.get_questions(domain)
    return questions, mock_create


def test_returns_five_questions_without_numbering():
    output = (
        "1. What is a list?\n"
        "2. What is a dict?\n"
        "3. What is a tuple?\n"
        "4. What is a set?\n"
        "5. What is a generator?"
    )
    questions, _ = _run_with_model_output(output)
    assert questions == [
        "What is a list?",
        "What is a dict?",
        "What is a tuple?",
        "What is a set?",
        "What is a generator?",
    ]


def test_caps_output_at_five_questions():
    output = "\n".join(f"{i}. Question {i}" for i in range(1, 8))
    questions, _ = _run_with_model_output(output)
    assert len(questions) == 5


def test_blank_lines_are_ignored():
    output = "1. Q one\n\n2. Q two\n\n3. Q three\n\n4. Q four\n\n5. Q five"
    questions, _ = _run_with_model_output(output)
    assert questions == ["Q one", "Q two", "Q three", "Q four", "Q five"]


def test_domain_is_included_in_prompt():
    _, mock_create = _run_with_model_output("1. Q", domain="machine learning")
    user_message = mock_create.call_args.kwargs["messages"][1]["content"]
    assert "machine learning" in user_message
