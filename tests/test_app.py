from unittest.mock import MagicMock

import pytest

import app

FIVE_QUESTIONS = [f"Question {i}" for i in range(1, 6)]


@pytest.fixture
def mocked_manager(monkeypatch):
    manager = MagicMock()
    manager.questions = FIVE_QUESTIONS
    manager.evaluate_all.return_value = "FINAL RESULT"
    monkeypatch.setattr(app, "manager", manager)
    return manager


def test_start_begins_interview_and_shows_first_question(mocked_manager):
    outputs = app.start("python")
    mocked_manager.begin_interview.assert_called_once_with("python")
    assert outputs[0] == "**Q1:** Question 1"
    assert outputs[1] == 0  # question index reset
    assert outputs[2] == []  # answers reset


def test_next_step_advances_to_next_question(mocked_manager):
    outputs = app.next_step("my answer", 0, [])
    assert outputs[0] == "**Q2:** Question 2"
    assert outputs[4] == 1  # new question index
    assert outputs[5] == ["my answer"]
    mocked_manager.evaluate_all.assert_not_called()


def test_next_step_strips_whitespace_from_answers(mocked_manager):
    outputs = app.next_step("  padded  ", 0, [])
    assert outputs[5] == ["padded"]


def test_fifth_answer_triggers_evaluation(mocked_manager):
    previous = ["a1", "a2", "a3", "a4"]
    outputs = app.next_step("a5", 4, previous)
    mocked_manager.evaluate_all.assert_called_once_with("a1---a2---a3---a4---a5")
    assert outputs[4] == 5
    assert outputs[5] == ["a1", "a2", "a3", "a4", "a5"]
