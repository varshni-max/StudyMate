
import streamlit as st

from Storage.database import load_tasks, save_tasks
from agent.task_manager import (
    mark_completed,
    get_pending_tasks,
    get_completed_tasks
)

st.set_page_config(
    page_title="StudyMate",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyMate")
st.caption("Your Personal AI Study Assistant")

# Load tasks
if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

tasks = st.session_state.tasks

# Sidebar
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Task Manager", "Study Planner", "AI Assistant"]
)

pending = get_pending_tasks(tasks)
completed = get_completed_tasks(tasks)


if page == "Dashboard":
    st.header("📊 Study Progress Dashboard")

    total = len(tasks)
    completed_count = len(completed)
    pending_count = len(pending)

    progress = completed_count / total if total else 0

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tasks", total)
    col2.metric("Completed", completed_count)
    col3.metric("Pending", pending_count)

    st.subheader("Overall Progress")
    st.progress(progress)
    st.write(f"{progress * 100:.1f}% completed")

    st.divider()

    st.subheader("📌 Pending Tasks")

    if pending:
        for task in pending:
            st.write(
                f"📖 **{task['subject']}** — {task['topic']}"
            )
    else:
        st.success("All tasks completed!")
        
    st.subheader("✅ Completed Tasks")

    if completed:
        for task in completed:
            st.write(
                f"**{task['subject']}** — {task['topic']}"
            )
    else:
        st.info("No completed tasks yet.")


elif page == "Task Manager":
    st.header("📝 Task Manager")

    with st.form("add_task"):
        subject = st.text_input("Subject")
        topic = st.text_input("Topic")
        difficulty = st.slider("Difficulty", 1, 5, 3)
        days_left = st.number_input("Days left", min_value=0, value=7)

        submitted = st.form_submit_button("Add Task")

        if submitted:
            if subject.strip() and topic.strip():
                new_task = {
                    "subject": subject,
                    "topic": topic,
                    "difficulty": difficulty,
                    "days_left": days_left,
                    "completed": False
                }

                tasks.append(new_task)
                save_tasks(tasks)
                st.success("Task added!")
                st.rerun()
            else:
                st.warning("Enter both subject and topic.")

    st.subheader("Your Tasks")

    for i, task in enumerate(tasks):
        col1, col2 = st.columns([4, 1])

        with col1:
            status = "✅" if task["completed"] else "⏳"
            st.write(
                f"{status} **{task['subject']}** — {task['topic']}"
            )

        with col2:
            if not task["completed"]:
                if st.button("Complete", key=f"complete_{i}"):
                    mark_completed(tasks, i + 1)
                    save_tasks(tasks)
                    st.rerun()

elif page == "Study Planner":
    from agent.study_planner import create_study_plan

    st.header("📅 Your Personal Study Plan")

    available_hours = st.number_input(
        "How many hours can you study today?",
        min_value=1,
        max_value=12,
        value=4
    )

    if st.button("Generate My Study Plan"):
        if not pending:
            st.success("No pending tasks! You're all caught up.")
        else:
            plan = create_study_plan(pending, available_hours)

            st.subheader("Today's Schedule")

            for item in plan:
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.write(
                        f"📖 **{item['subject']}** — {item['topic']}"
                    )

                with col2:
                    st.write(f"**{item['hours']} hours**")

            total = sum(item["hours"] for item in plan)

            st.success(f"Total allocated time: {total} hours")


elif page == "AI Assistant":
    from agent.llm_brain import (
        chat_with_llama,
        clear_memory,
        view_memory
    )

    st.header("🤖 StudyMate AI Assistant")
    st.caption("Powered by your local Llama model")

    # Display conversation
    history = st.session_state.get("chat_display", [])

    for message in history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Chat input
    user_message = st.chat_input("Ask StudyMate something...")

    if user_message:
        history.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):
            st.write(user_message)

        with st.chat_message("assistant"):
            with st.spinner("StudyMate is thinking..."):
                response = chat_with_llama(user_message)
                st.write(response)

        history.append({
            "role": "assistant",
            "content": response
        })

        st.session_state.chat_display = history

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        if st.button("View Memory"):
            st.write("Your conversation memory is stored in JSON.")

    with col2:
        if st.button("Clear Memory"):
            clear_memory()
            st.session_state.chat_display = []
            st.success("Conversation memory cleared!")
            st.rerun()
