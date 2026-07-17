import gradio as gr
from dotenv import load_dotenv
from Interview_Manager import InterviewManager

load_dotenv()
manager = InterviewManager()

with gr.Blocks(
    theme=gr.themes.Soft(),
    css="""
    body { background-color: #000000; color: white; }
    textarea, select, button, input {
        background-color: white !important;
        color: black !important;
        border: 1px solid #444 !important;
    }
    """
) as ui:
    gr.Markdown("## 🤖 Welcome to the AI Interview Chatbot")

    greet_output = gr.Markdown("👋 Hello! I'm your AI interviewer. First, enter a topic you'd like to be interviewed on.")

    topic_input = gr.Textbox(label="Enter Interview Topic", placeholder="Type your topic here...", interactive=True, visible=True, lines=1)
    start_btn = gr.Button("Start Interview", visible=True)
    question_display = gr.Markdown(visible=False)
    answer_box = gr.Textbox(label="Your Answer", visible=False, lines=3)
    next_btn = gr.Button("Next Question", visible=False)
    result = gr.Markdown(visible=False)

    question_index = gr.State(0)
    answers = gr.State([])

    def start(topic):
        manager.begin_interview(topic)
        first_question = manager.questions[0]
        return (
            f"**Q1:** {first_question}",
            0, [],  # state vars
            gr.update(visible=False),
            gr.update(visible=False),
            gr.update(visible=False),
            gr.update(visible=True),
            gr.update(visible=True),
            gr.update(visible=True),
            gr.update(visible=False),
        )

    def next_step(answer, q_idx, answer_list):
        try:
            answer_list.append(answer.strip())
        except:
            answer_list = []
        q_idx += 1

        if q_idx >= 5:
            combined = '---'.join(answer_list)
            result_text = manager.evaluate_all(combined)
            return (
                gr.update(visible=False),
                gr.update(visible=False),
                gr.update(visible=False),
                gr.update(value=result_text, visible=True),
                q_idx,
                answer_list
            )

        next_question = manager.questions[q_idx]
        return (
            f"**Q{q_idx+1}:** {next_question}",
            gr.update(value=""),
            gr.update(visible=True),
            gr.update(visible=False),
            q_idx,
            answer_list
        )

    start_btn.click(
        fn=start,
        inputs=topic_input,
        outputs=[
            question_display, question_index, answers,
            topic_input, start_btn, greet_output,
            question_display, answer_box, next_btn, result
        ]
    )

    next_btn.click(
        fn=next_step,
        inputs=[answer_box, question_index, answers],
        outputs=[question_display, answer_box, next_btn, result, question_index, answers]
    )

if __name__ == "__main__":
    ui.queue().launch()
