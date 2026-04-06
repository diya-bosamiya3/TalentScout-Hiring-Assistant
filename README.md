1. User opens chatbot
2. UUID is generated
3. Chatbot greets user
4. Collects candidate details (step-by-step)
5. Candidate enters tech stack
6. Grok generates technical questions
7. Bot asks questions ONE BY ONE
8. Candidate answers each question
9. Answers are stored
10. Final data saved (UUID + details + Q&A)
11. Chat ends professionally

# 🤖 TalentScout Hiring Assistant

## 📌 Project Overview

TalentScout Hiring Assistant is an AI-powered chatbot designed to streamline the initial candidate screening process for a recruitment agency.

The chatbot interacts with candidates, collects essential information, and dynamically generates technical interview questions based on the candidate’s declared tech stack using a Large Language Model (LLM).

---

## 🚀 Features

### 🧑‍💼 Candidate Information Collection

* Full Name
* Email Address (validated)
* Phone Number (validated)
* Years of Experience
* Desired Role
* Current Location
* Tech Stack

---

### 🧠 AI-Powered Technical Screening

* Generates **3–5 tailored questions** based on the candidate’s tech stack
* Supports both **technical and non-technical domains**
* Ensures **context-aware question generation** using prompt engineering

---

### 💬 Conversational Chat Interface

* Built with **Streamlit**
* Smooth chat-like interaction
* Automatic input clearing
* Structured conversation flow

---

### 🧾 Data Storage

* Candidate data stored in **JSON format**
* Includes:

  * Candidate details
  * Generated questions
  * Candidate answers
  * Timestamp

---

### 🔄 Smart Flow Handling

* Maintains conversation state
* Handles invalid inputs (email/phone)
* Prevents infinite loops
* Graceful conversation ending

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit** (Frontend UI)
* **LLM API (Groq / OpenAI-compatible)**
* JSON (Data Storage)

---

## 🧠 Prompt Engineering

The system uses structured prompts to guide the LLM:

* Dynamically injects user-provided tech stack
* Restricts model to generate only relevant questions
* Prevents unnecessary explanations or reasoning
* Ensures consistent output format

Example prompt strategy:

* Role-based instruction ("You are a technical interviewer")
* Strict formatting rules
* Output filtering for clean UI display

---

## 📁 Project Structure

```
talentscout-hiring-assistant/
│
├── app.py                # Main Streamlit application
├── llm_engine.py        # LLM API interaction
├── prompts.py           # Prompt templates
├── state_manager.py     # Chat state handling
├── utils.py             # Validation & data storage
├── config.py            # API keys and settings
│
├── data/
│   └── candidates.json  # Stored candidate data
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```
git clone https://github.com/your-username/talentscout-hiring-assistant.git
cd talentscout-hiring-assistant
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Set Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

### 4. Run the Application

```
streamlit run app.py
```

---

## ▶️ Usage Guide

1. Launch the app
2. Enter candidate details step-by-step
3. Provide tech stack
4. Answer generated questions
5. Data is automatically stored

---

## 🔐 Data Privacy

* No real personal data is required
* All data is stored locally in JSON
* Designed with basic data protection practices

---

## ⚡ Challenges & Solutions

| Challenge                             | Solution                       |
| ------------------------------------- | ------------------------------ |
| LLM generating irrelevant output      | Strict prompt engineering      |
| Extra reasoning text (e.g. `<think>`) | Output cleaning function       |
| Infinite question loop                | Limited to 5 questions         |
| Input handling issues in Streamlit    | Used session state & callbacks |
| Data persistence                      | Implemented JSON-based storage |

---

## 🎯 Future Enhancements

* Sentiment analysis during responses
* Multilingual support
* Candidate scoring system
* Database integration (PostgreSQL/MySQL)
* Cloud deployment (AWS/GCP)

---

## 🎥 Demo

*(Add your Loom or video link here)*

---

## 👩‍💻 Author

**Diya Bosamiya**
LinkedIn: https://www.linkedin.com/in/diya-bosamiya-a9b369241

---

## ⭐ Conclusion

This project demonstrates:

* Real-world use of LLMs
* Prompt engineering skills
* Full-stack AI application development
* Clean UI/UX and structured data handling

---
