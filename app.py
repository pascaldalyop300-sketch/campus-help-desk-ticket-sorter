import streamlit as st
import pandas as pd
import uuid
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline

st.set_page_config(page_title="Campus Help Desk Ticket Sorter", page_icon="🎫")

# Load dataset (or replace with pd.read_csv("complaints.csv"))
@st.cache_resource
def train_model():
    df = pd.read_csv("complaints.csv")
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), stop_words="english")),
        ("clf", LinearSVC())
    ])
    model.fit(df["complaint"], df["category"])
    return model

def assign_priority(text):
    t = text.lower()
    if any(w in t for w in ["urgent", "emergency", "fire", "sparking", "flood", "locked", "failed", "down", "no electricity"]):
        return "High"
    elif any(w in t for w in ["broken", "leaking", "error", "delay", "pending", "slow", "not working"]):
        return "Medium"
    return "Low"

st.title("Campus Help Desk Ticket Sorter")
st.write("Enter a student complaint below to automatically route it to the right campus department and assign priority.")

complaint = st.text_area("Student Complaint", placeholder="e.g., My student portal password is not working and I cannot register courses.")

if st.button("Submit Ticket"):
    if not complaint.strip():
        st.warning("Please enter a complaint before submitting.")
    else:
        model = train_model()
        department = model.predict([complaint])[0]
        priority = assign_priority(complaint)
        ticket_id = f"TKT-{uuid.uuid4().hex[:6].upper()}"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        st.success("Ticket Routed Successfully!")
        col1, col2, col3 = st.columns(3)
        col1.metric("Ticket ID", ticket_id)
        col2.metric("Department", department)
        col3.metric("Priority", priority)
        st.caption(f"Submitted at: {timestamp}")
