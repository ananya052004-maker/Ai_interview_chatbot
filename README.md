AI Interview Chatbot

This project is an interactive interview chatbot that helps users prepare for technical interviews. It asks topic-based questions, evaluates answers, and provides feedback on how the response can be improved. The platform combines simple web deployment with Python-based agents that handle question generation, evaluation, and feedback.

Overview

The chatbot starts by asking the user to choose or enter a topic for the interview, such as DSA, OOP, or DBMS. It then asks relevant questions, listens to the user’s answers, and gives constructive feedback on accuracy, clarity, and completeness.
The system was designed to simulate a real interview environment and help users understand their strengths and areas for improvement.

Features

Topic-based interviews with domain-specific questions

Automated evaluation and feedback for each answer

Real-time conversation flow using Python agents

Scalable backend built with Flask

Deployed on Hugging Face for easy access

Simple, clean web interface

Tech Stack

Frontend: Streamlit / Gradio (for Hugging Face UI)

Backend: Python, Flask

NLP: Transformers / NLTK for text understanding and feedback generation

Database: Firebase Firestore (optional for session tracking)

Deployment: Hugging Face Spaces

How It Works

The chatbot greets the user and asks for a topic.

Once the topic is chosen, it generates a series of interview questions.

The user answers each question in the chat interface.

The Python agent evaluates the response and gives short, meaningful feedback.

At the end of the session, a short summary is shown.
