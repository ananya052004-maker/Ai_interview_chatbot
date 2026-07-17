from unittest.mock import patch

import Interview_Manager as im
from Interview_Manager import InterviewManager

FIVE_QUESTIONS = [f"Question {i}" for i in range(1, 6)]


def make_manager_with_questions():
    manager = InterviewManager()
    manager.domain = "python"
    manager.questions = FIVE_QUESTIONS
    return manager


def test_begin_interview_stores_domain_and_questions():
    manager = InterviewManager()
    with patch.object(im, "get_questions", return_value=FIVE_QUESTIONS) as mock_q:
        text = manager.begin_interview("python")
    mock_q.assert_called_once_with("python")
    assert manager.domain == "python"
    assert manager.questions == FIVE_QUESTIONS
    assert "**Selected Domain:** python" in text
    for question in FIVE_QUESTIONS:
        assert question in text


def test_evaluate_all_rejects_fewer_than_five_answers():
    manager = make_manager_with_questions()
    result = manager.evaluate_all("only one---two---three")
    assert result.startswith("❌")


def test_evaluate_all_averages_scores():
    manager = make_manager_with_questions()
    scores = iter([6, 8, 7, 9, 10])  # average 8.0
    with patch.object(
        im, "get_feedback_and_score", side_effect=lambda q, a: ("Nice.", next(scores))
    ):
        result = manager.evaluate_all("a---b---c---d---e")
    assert "🎯 **Final Score: 8/10**" in result


def test_evaluate_all_includes_per_question_feedback():
    manager = make_manager_with_questions()
    with patch.object(im, "get_feedback_and_score", return_value=("Solid answer.", 7)):
        result = manager.evaluate_all("a---b---c---d---e")
    for i in range(1, 6):
        assert f"**Q{i}:**" in result
    assert result.count("Solid answer.") == 5
    assert result.count("🏆 Score: 7/10") == 5


def test_final_score_never_drops_below_one():
    manager = make_manager_with_questions()
    with patch.object(im, "get_feedback_and_score", return_value=("Weak.", 0)):
        result = manager.evaluate_all("a---b---c---d---e")
    assert "Final Score: 1/10" in result


def test_final_score_never_exceeds_ten():
    manager = make_manager_with_questions()
    with patch.object(im, "get_feedback_and_score", return_value=("Perfect.", 12)):
        result = manager.evaluate_all("a---b---c---d---e")
    assert "Final Score: 10/10" in result


def test_each_answer_is_paired_with_its_question():
    manager = make_manager_with_questions()
    calls = []

    def record(question, answer):
        calls.append((question, answer))
        return ("Ok.", 5)

    with patch.object(im, "get_feedback_and_score", side_effect=record):
        manager.evaluate_all("a1---a2---a3---a4---a5")

    assert calls == [(FIVE_QUESTIONS[i], f"a{i + 1}") for i in range(5)]
