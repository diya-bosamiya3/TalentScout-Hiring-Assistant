import streamlit as st
from state_manager import get_initial_state
from utils import validate_email, validate_phone, save_candidate
from llm_engine import generate_questions

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="TalentScout AI", page_icon="🤖")

# ------------------ SESSION STATE ------------------
if "state" not in st.session_state:
    st.session_state.state = get_initial_state()

if "chat" not in st.session_state:
    st.session_state.chat = []

if "user_input" not in st.session_state:
    st.session_state.user_input = ""

# ------------------ CLEAN FUNCTION ------------------
def clean_questions(text):
    lines = text.split("\n")
    questions = []

    for line in lines:
        line = line.strip()

        # Skip unwanted lines
        if (
            not line
            or "think" in line.lower()
            or "technology:" in line.lower()   # ✅ REMOVE HEADERS
            or "first" in line.lower()
            or "let" in line.lower()
            or "starting" in line.lower()
            or "i need" in line.lower()
        ):
            continue

        # Keep only real questions
        if line.startswith("-"):
            questions.append(line[1:].strip())

    return questions[:5]   # ✅ LIMIT to 5 QUESTIONS ONLY

def submit_input():
    user_input = st.session_state.user_input

    if user_input.strip():
        reply, st.session_state.state = handle_chat(
            user_input,
            st.session_state.state
        )

        st.session_state.chat.append(("You", user_input))
        st.session_state.chat.append(("Bot", reply))

        # Clear input safely
        st.session_state.user_input = ""
# ------------------ CHAT LOGIC ------------------
def handle_chat(user_input, state):
    step = state["step"]

    # 🚫 STOP after completion
    if step == "end":
        return "🙏 Your interview is already completed. Our team will contact you soon.", state

    if step == "greeting":
        state["step"] = "ask_name"
        return "👋 Welcome to TalentScout Hiring Assistant!\n\nWhat is your full name?", state

    elif step == "ask_name":
        state["data"]["name"] = user_input
        state["step"] = "ask_email"
        return "📧 Enter your email:", state

    elif step == "ask_email":
        if not validate_email(user_input):
            return "❌ Invalid email. Try again:", state

        state["data"]["email"] = user_input
        state["step"] = "ask_phone"
        return "📱 Enter your phone number:", state

    elif step == "ask_phone":
        if not validate_phone(user_input):
            return "❌ Invalid phone number. Enter at least 10 digits:", state

        state["data"]["phone"] = user_input
        state["step"] = "ask_experience"
        return "💼 Years of experience?", state

    elif step == "ask_experience":
        state["data"]["experience"] = user_input
        state["step"] = "ask_role"
        return "🎯 Desired role?", state

    elif step == "ask_role":
        state["data"]["role"] = user_input
        state["step"] = "ask_location"
        return "📍 Current location?", state

    elif step == "ask_location":
        state["data"]["location"] = user_input
        state["step"] = "ask_tech_stack"
        return "🛠️ Enter your tech stack:", state

    elif step == "ask_tech_stack":
        state["data"]["tech_stack"] = user_input

        questions_text = generate_questions(user_input)
        questions = clean_questions(questions_text)

        if not questions:
            return "⚠️ Couldn't generate questions. Try again.", state

        state["questions"] = questions
        state["step"] = "ask_questions"
        state["current_question_index"] = 0

        return f"🧠 Technical Screening Started!\n\nQuestion 1:\n{questions[0]}", state

    elif step == "ask_questions":
        if user_input:
            state["answers"].append(user_input)
            state["current_question_index"] += 1

        if state["current_question_index"] < len(state["questions"]):
            q_num = state["current_question_index"] + 1
            next_q = state["questions"][state["current_question_index"]]
            return f"Question {q_num}:\n{next_q}", state

        else:
            # ✅ Save only ONCE
            qa_list = [
                {"question": q, "answer": a}
                for q, a in zip(state["questions"], state["answers"])
            ]

            final_data = {
                "id": state["candidate_id"],
                **state["data"],
                "questions_and_answers": qa_list
            }

            save_candidate(final_data)

            # ✅ IMPORTANT FIX
            state["step"] = "end"

            return "✅ Thank you! Your responses are recorded.\n\nOur team will contact you soon.", state

    return "⚠️ Something went wrong.", state
# ------------------ UI ------------------
st.title("🤖 TalentScout Hiring Assistant")

# 🎯 If interview is completed → show closing screen
if st.session_state.state["step"] == "end":
    st.success("✅ Interview Completed Successfully!")

    st.markdown("""
    ### 🎉 Thank You for Applying!

    Your responses have been recorded successfully.  
    Our team will review your profile and contact you soon.

    🚀 Good luck!
    """)

    # Optional restart button
    if st.button("🔄 Start New Interview"):
        st.session_state.state = get_initial_state()
        st.session_state.chat = []
        st.session_state.user_input = ""
        st.rerun()

else:
    # ------------------ NORMAL CHAT UI ------------------

    # Display chat
    for sender, msg in st.session_state.chat:
        if sender == "You":
            st.markdown(f"🧑 **You:** {msg}")
        else:
            st.markdown(f"🤖 **Bot:** {msg}")

    # Input box (only active if NOT finished)
    st.text_input("Type your answer...", key="user_input", on_change=submit_input)

    # Auto start
    if not st.session_state.chat:
        reply, st.session_state.state = handle_chat("", st.session_state.state)
        st.session_state.chat.append(("Bot", reply))
        st.rerun()

# import gradio as gr
# from state_manager import get_initial_state
# from utils import validate_email, validate_phone
# from llm_engine import generate_questions
# from utils import save_candidate

# # Main chatbot logic
# def handle_chat(user_input, state):
#     step = state["step"]

#     # GREETING
#     if step == "greeting":
#         state["step"] = "ask_name"
#         return "👋 Welcome to TalentScout Hiring Assistant!\n\nLet's get started.\n\nWhat is your full name?", state

#     # NAME
#     elif step == "ask_name":
#         state["data"]["name"] = user_input
#         state["step"] = "ask_email"
#         return "📧 Please enter your email address:", state

#     # EMAIL
#     elif step == "ask_email":
#         if not validate_email(user_input):
#             return "❌ Invalid email. Please enter a valid email:", state

#         state["data"]["email"] = user_input
#         state["step"] = "ask_phone"
#         return "📱 Enter your phone number:", state

#     # PHONE
#     elif step == "ask_phone":
#         if not validate_phone(user_input):
#             return "❌ Invalid phone number. Enter at least 10 digits:", state

#         state["data"]["phone"] = user_input
#         state["step"] = "ask_experience"
#         return "💼 How many years of experience do you have?", state

#     # EXPERIENCE
#     elif step == "ask_experience":
#         state["data"]["experience"] = user_input
#         state["step"] = "ask_role"
#         return "🎯 What position are you applying for?", state

#     # ROLE
#     elif step == "ask_role":
#         state["data"]["role"] = user_input
#         state["step"] = "ask_location"
#         return "📍 What is your current location?", state

#     # LOCATION
#     elif step == "ask_location":
#         state["data"]["location"] = user_input
#         state["step"] = "ask_tech_stack"
#         return "🛠️ Enter your tech stack (e.g., Python, Django, MySQL):", state

#     # TECH STACK
#     elif step == "ask_tech_stack":
#         state["data"]["tech_stack"] = user_input

#         # Generate questions using Grok
#         questions_text = generate_questions(user_input)

#         # Store raw questions
#         state["questions"] = [q for q in questions_text.split("\n") if q.strip()]

#         state["step"] = "ask_questions"
#         state["current_question_index"] = 0

#         return f"🧠 Technical screening starting now!\n\n👉 {state['questions'][0]}", state
#     elif step == "ask_questions":
#         idx = state["current_question_index"]
#         questions = state["questions"]

#         # Store previous answer
#         if user_input:
#             state["answers"].append(user_input)
#             state["current_question_index"] += 1

#         # Ask next question
#         if state["current_question_index"] < len(questions):
#             next_q = questions[state["current_question_index"]]
#             return f"👉 {next_q}", state

#         else:
#             state["step"] = "end"

#             # Prepare Q&A
#             qa_list = []
#             for q, a in zip(state["questions"], state["answers"]):
#                 qa_list.append({
#                     "question": q,
#                     "answer": a
#                 })

#             # Final data
#             final_data = {
#                 "id": state["candidate_id"],
#                 **state["data"],
#                 "questions_and_answers": qa_list
#             }

#             # Save data
#             save_candidate(final_data)

#             return "✅ Thank you! Your responses have been recorded.\n\nOur team will contact you soon.", state
#     # FALLBACK
#     return "⚠️ Something went wrong. Please restart.", state



# # Gradio response handler
# def respond(message, chat_history, state):
#     if chat_history is None:
#         chat_history = []

#     reply, state = handle_chat(message, state)

#     chat_history.append({"role": "user", "content": message})
#     chat_history.append({"role": "assistant", "content": reply})

#     return "", chat_history, state


# # UI
# with gr.Blocks() as app:
#     gr.Markdown("# 🤖 TalentScout Hiring Assistant")

#     chatbot = gr.Chatbot(value=[], type="messages")
#     msg = gr.Textbox(placeholder="Type your answer here...")
#     state = gr.State(get_initial_state())

#     msg.submit(respond, [msg, chatbot, state], [msg, chatbot, state])

# app.launch()
# def start_chat():
#     state = get_initial_state()
#     reply, state = handle_chat("", state)
#     return [{"role": "assistant", "content": reply}], state

# app.load(start_chat, outputs=[chatbot, state])