from agents.Greeting_Agent import greet
from agents.Question_Agent import get_questions
from agents.Feedback_Agent import get_feedback_and_score

class InterviewManager:
    def __init__(self):
        self.domain = ""
        self.questions = []

    def begin_interview(self, domain):
        self.domain = domain
        self.questions = get_questions(domain)
        text = greet() + f"\n\n**Selected Domain:** {domain}\n\n**Answer the following 5 questions:**\n"
        for i, q in enumerate(self.questions, 1):
            text += f"\n{i}. {q}"
        return text

    def evaluate_all(self, user_input):
        answers = user_input.strip().split('---')
        if len(answers) < 5:
            return "❌ Please provide answers to all 5 questions, separated by '---'"

        total_score = 0
        feedback_output = ""
        for i in range(5):
            fb, score = get_feedback_and_score(self.questions[i], answers[i])
            total_score += score
            feedback_output += f"\n**Q{i+1}:** {self.questions[i]}\n💬 Answer: {answers[i].strip()}\n🧠 Feedback: {fb}\n🏆 Score: {score}/10\n\n"

        final_score = max(1, min(10, round(total_score / 5)))
        return feedback_output + f"\n\n🎯 **Final Score: {final_score}/10**"
