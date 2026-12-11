
import streamlit as st

st.set_page_config(
    page_title="StudyMate",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyMate")
st.subheader("Your Personal AI Study Assistant")

st.write(
    "Plan your studies, track your progress, "
    "and get intelligent study recommendations."
)

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Dashboard",
        "Task Manager",
        "Study Planner",
        "AI Assistant"
    ]
)

if page == "Dashboard":
    st.header("Dashboard")
    st.info("Your study overview will appear here.")

elif page == "Task Manager":
    st.header("Task Manager")
    st.info("Manage your study tasks here.")

elif page == "Study Planner":
    st.header("Study Planner")
    st.info("Your study plan will appear here.")

elif page == "AI Assistant":
    st.header("AI Assistant")
    st.info("Chat with StudyMate here.")
