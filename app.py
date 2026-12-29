import json
import difflib
from pathlib import Path
import streamlit as st

APP_DIR = Path(__file__).parent
FAQ_FILE = APP_DIR / "data" / "faqs.json"

st.set_page_config(page_title="College Enquiry Assistant", page_icon="🎓", layout="centered")

@st.cache_data
def load_faqs():
    with FAQ_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)

faqs = load_faqs()

def find_answer(question):
    q = question.strip().lower()
    if not q:
        return None, 0
    # Compare against both stored questions and category names.
    questions = [item["question"].lower() for item in faqs]
    match = difflib.get_close_matches(q, questions, n=1, cutoff=0.28)
    if match:
        idx = questions.index(match[0])
        score = difflib.SequenceMatcher(None, q, match[0]).ratio()
        return faqs[idx], score
    # Basic keyword fallback for short or differently phrased queries.
    q_words = set(q.split())
    best, best_score = None, 0
    for item in faqs:
        words = set(item["question"].lower().replace("?", "").split())
        score = len(q_words & words) / max(1, len(q_words | words))
        if score > best_score:
            best, best_score = item, score
    return best, best_score

st.title("🎓 College Enquiry Assistant")
st.caption("Ask about admissions, courses, fees, placements, campus, games, feedback and student support.")

with st.sidebar:
    st.header("College setup")
    st.info("This is a starter FAQ chatbot. Replace placeholder answers with verified information from your college before sharing it with students.")
    st.metric("FAQs loaded", len(faqs))
    categories = sorted(set(x["category"] for x in faqs))
    st.write("**Topics covered**")
    for category in categories:
        st.write("•", category)
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Type your college-related question...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    item, score = find_answer(prompt)
    if item and score >= 0.12:
        answer = item["answer"]
        response = f"**{answer}**\n\n_Category: {item['category']}_"
        if "Add " in answer or "Please add" in answer or "here" in answer.lower():
            response += "\n\n⚠️ This answer is a setup placeholder. Please update it with your college's verified information."
    else:
        response = ("I could not find a reliable answer in the current college FAQ. "
                    "Please contact the college enquiry desk, or add this question and its verified answer to `data/faqs.json`.")
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

st.divider()
st.caption("Starter version: FAQ matching only. It does not use an external AI API and does not invent live college information.")
