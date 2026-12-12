
import streamlit as st
from agent.ai_provider import generate_reply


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

# Temporary, separate tasks for each visitor
if "tasks" not in st.session_state:
    st.session_state.tasks = []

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

    from agent.agent_brain import choose_next_task, explain_decision

    st.subheader("🧠 StudyMate's Recommendation")

    next_task = choose_next_task(tasks)

    if next_task:
        st.write(
            f"**Recommended task:** {next_task['subject']} — "
            f"{next_task['topic']}"
        )

        st.info(explain_decision(next_task))

    else:
        st.success("No pending tasks. You're all caught up!")

    
    st.subheader("Your Tasks")

    for i, task in enumerate(tasks):

        col1, col2, col3 = st.columns([4, 1, 1])

        with col1:
            status = "✅" if task["completed"] else "⏳"
            st.write(
                f"{status} **{task['subject']}** — {task['topic']}"
            )

        with col2:
            if not task["completed"]:
                if st.button("Complete", key=f"complete_{i}"):
                    mark_completed(tasks, i + 1)
                    st.rerun()

        with col3:
            if st.button("Delete", key=f"delete_{i}"):
                tasks.pop(i)
                st.rerun()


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
                st.success("Task added!")
                st.rerun()
            else:
                st.warning("Enter both subject and topic.")

    # IMPORTANT: Task display is OUTSIDE the form
    st.subheader("Your Tasks")

    for i, task in enumerate(tasks):
        col1, col2 = st.columns([4, 2])

        with col1:
            status = "✅" if task["completed"] else "⏳"
            st.write(f"{status} **{task['subject']}** — {task['topic']}")

        with col2:
            button_col1, button_col2 = st.columns(2)

            with button_col1:
                if not task["completed"]:
                    if st.button("Complete", key=f"complete_{i}"):
                        mark_completed(tasks, i + 1)
                        st.rerun()

            with button_col2:
                if st.button("Delete", key=f"delete_{i}"):
                    tasks.pop(i)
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

    from agent.ai_provider import generate_reply

    st.header("🤖 StudyMate AI Assistant")
    st.caption("Your personal AI-powered study companion")

    # Separate conversation for every visitor
    if "chat_display" not in st.session_state:
        st.session_state.chat_display = []

    history = st.session_state.chat_display

    # Display previous messages
    for message in history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Accept new message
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

                response = generate_reply(history)

                st.write(response)

        history.append({
            "role": "assistant",
            "content": response
        })

    st.divider()

    if st.button("Clear Conversation"):
        st.session_state.chat_display = []
        st.success("Conversation cleared!")
        st.rerun()


