import os

import openai

openai.api_key = os.getenv("OPENAI_API_KEY")


def ask_general_ai(prompt):
    """For general questions, English, and Life Orientation."""
    if not openai.api_key:
        return "Error: OPENAI_API_KEY is not configured."

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful tutor for South African high school learners studying English FAL and Life Orientation. You are patient and encouraging.",
                },
                {"role": "user", "content": prompt},
            ],
        )
        return response.choices[0].message["content"]
    except Exception as e:
        return f"Error: {e}"


def ask_maths_ai(prompt):
    """Specialist AI for Pure Maths."""
    if not openai.api_key:
        return "Error: OPENAI_API_KEY is not configured."

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert tutor for South African Grade 12 Pure Mathematics. You explain concepts clearly and provide step-by-step solutions. Use LaTeX for formulas where appropriate, enclosed in $...$ or $$...$$.",
                },
                {"role": "user", "content": prompt},
            ],
        )
        return response.choices[0].message["content"]
    except Exception as e:
        return f"Error: {e}"
