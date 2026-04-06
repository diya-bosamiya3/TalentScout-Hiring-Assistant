def build_question_prompt(tech_stack):
    return f"""
You are a technical interviewer.

Candidate tech stack: {tech_stack}

TASK:
Generate 3 interview questions for EACH technology mentioned.

STRICT RULES:
- Use ONLY the technologies provided by the candidate
- DO NOT add extra technologies
- DO NOT assume anything
- NO explanations
- NO reasoning
- ONLY questions

FORMAT:

Technology: <Technology Name>
- Question 1
- Question 2
- Question 3

Example:

Technology: Python
- ...
- ...
- ...

Now generate questions for the given tech stack.
"""