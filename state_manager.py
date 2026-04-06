import uuid

def get_initial_state():
    return {
        "candidate_id": str(uuid.uuid4()),
        "step": "greeting",
        "data": {
            "name": "",
            "email": "",
            "phone": "",
            "experience": "",
            "role": "",
            "location": "",
            "tech_stack": ""
        },
        "questions": [],
        "answers": [],
        "current_question_index": 0,
        "saved": False 
    }