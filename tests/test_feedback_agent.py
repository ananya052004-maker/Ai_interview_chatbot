from unittest.mock import patch

from agents import Feedback_Agent
from tests.helpers import fake_completion


def _run_with_model_output(content):
    with patch.object(
        Feedback_Agent.client.chat.completions,
        "create",
        return_value=fake_completion(content),
    ) as mock_create:
        feedback, score = Feedback_Agent.get_feedback_and_score(
            "What is Python?", "A programming language."
        )
    return feedback, score, mock_create


def test_parses_wellformed_feedback_and_score():
    feedback, score, _ = _run_with_model_output(
        "Feedback:\nClear and concise answer.\n\nScore:\n8"
    )
    assert feedback == "Clear and concise answer."
    assert score == 8


def test_score_is_extracted_from_noisy_score_line():
    feedback, score, _ = _run_with_model_output(
        "Feedback:\nGood depth.\n\nScore:\n9 out of ten"
    )
    assert feedback == "Good depth."
    assert score == 9


def test_unparseable_output_falls_back_to_defaults():
    feedback, score, _ = _run_with_model_output("total gibberish with no sections")
    assert feedback == "Feedback not available."
    assert score == 1


def test_score_line_without_digits_uses_fallback():
    feedback, score, _ = _run_with_model_output("Feedback:\nOk.\n\nScore:\nN/A")
    assert feedback == "Could not parse feedback correctly."
    assert score == 1


def test_question_and_answer_are_sent_to_model():
    _, _, mock_create = _run_with_model_output("Feedback:\nFine.\n\nScore:\n5")
    prompt = mock_create.call_args.kwargs["messages"][0]["content"]
    assert "What is Python?" in prompt
    assert "A programming language." in prompt
