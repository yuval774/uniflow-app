import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_sortables import sort_items
import database as db

# ============= PAGE CONFIGURATION =============
st.set_page_config(
    page_title="UniFlow - Student Productivity",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============= CUSTOM STYLING =============
st.markdown("""
<style>
    /* Main dark theme overrides */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    }
    
    /* Header styling */
    h1 {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        text-align: center;
        padding: 1rem 0;
    }
    
    h2 {
        color: #a78bfa;
        font-weight: 600;
    }
    
    h3 {
        color: #c4b5fd;
        font-weight: 500;
    }
    
    /* Task card styling */
    .task-card {
        background: rgba(167, 139, 250, 0.1);
        border-left: 4px solid #a78bfa;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .task-card:hover {
        background: rgba(167, 139, 250, 0.2);
        transform: translateX(5px);
    }
    
    /* Column styling */
    .column-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.75rem;
        border-radius: 8px;
        text-align: center;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    
    /* Metric styling */
    [data-testid="stMetricValue"] {
        color: #a78bfa;
        font-size: 2rem;
        font-weight: 700;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# ============= DATABASE INITIALIZATION =============
db.init_db()

# ============= SESSION STATE INITIALIZATION =============
if 'refresh_counter' not in st.session_state:
    st.session_state.refresh_counter = 0

# ============= HEADER =============
st.markdown("# 🎓 UniFlow")
st.markdown("### Your All-in-One Student Productivity Hub")
st.markdown("---")

# ============= SIDEBAR - GPA VISUALIZER =============
with st.sidebar:
    st.markdown("## 📊 GPA Visualizer")
    st.markdown("---")
    
    # Add new grade form
    with st.form("add_grade_form", clear_on_submit=True):
        st.markdown("#### Add Course Grade")
        course_name = st.text_input("Course Name", placeholder="e.g., Data Structures")
        grade = st.slider("Grade (0-100)", 0, 100, 85)
        credits = st.selectbox("Credits", [1, 2, 3, 4, 5], index=2)
        
        submit_grade = st.form_submit_button("➕ Add Grade")
        if submit_grade and course_name:
            db.add_grade(course_name, grade, credits)
            st.success(f"Added {course_name}!")
            st.rerun()
    
    st.markdown("---")
    
    # Display current GPA
    grades = db.get_all_grades()
    
    if grades:
        # Calculate weighted GPA
        gpa = db.calculate_gpa()
        st.metric("Current GPA", f"{gpa}")
        
        st.markdown("#### Course Performance")
        
        # Create bar chart
        df = pd.DataFrame(grades)
        fig, ax = plt.subplots(figsize=(8, len(grades) * 0.5 + 1))
        fig.patch.set_alpha(0.0)
        ax.patch.set_alpha(0.0)
        
        # Color code based on grade
        colors = ['#10b981' if g >= 90 else '#fbbf24' if g >= 70 else '#ef4444' 
                  for g in df['grade']]
        
        ax.barh(df['course_name'], df['grade'], color=colors, alpha=0.8)
        ax.set_xlabel('Grade', color='white', fontsize=10)
        ax.set_xlim(0, 100)
        ax.tick_params(colors='white', labelsize=9)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['bottom'].set_color('#a78bfa')
        ax.spines['left'].set_color('#a78bfa')
        ax.grid(axis='x', alpha=0.2, color='white')
        
        st.pyplot(fig)
        plt.close()
        
        st.markdown("---")
        st.markdown("#### All Grades")
        
        # Display all grades with delete option
        for grade_item in grades:
            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(f"**{grade_item['course_name']}**")
                st.caption(f"Grade: {grade_item['grade']} | Credits: {grade_item['credits']}")
            with col2:
                if st.button("🗑️", key=f"delete_grade_{grade_item['id']}"):
                    db.delete_grade(grade_item['id'])
                    st.rerun()
    else:
        st.info("No grades added yet. Add your first course above!")

# ============= MAIN AREA - KANBAN BOARD =============
st.markdown("## 📋 Task Board")

# Add new task form
with st.expander("➕ Add New Task", expanded=False):
    with st.form("add_task_form", clear_on_submit=True):
        col1, col2, col3 = st.columns([2, 2, 1])
        with col1:
            task_title = st.text_input("Task Title", placeholder="e.g., Study for Calculus exam")
        with col2:
            task_description = st.text_input("Description (optional)", placeholder="Chapter 5-8")
        with col3:
            task_status = st.selectbox("Status", ["To Do", "In Progress", "Done"])
        
        submit_task = st.form_submit_button("Add Task")
        if submit_task and task_title:
            db.add_task(task_title, task_description, task_status)
            st.success(f"Task '{task_title}' added!")
            st.rerun()

st.markdown("---")

# Kanban Board - Three columns
col1, col2, col3 = st.columns(3)

statuses = ["To Do", "In Progress", "Done"]
columns = [col1, col2, col3]
colors = ["#ef4444", "#fbbf24", "#10b981"]

for status, col, color in zip(statuses, columns, colors):
    with col:
        st.markdown(f'<div class="column-header" style="background: {color};">{status}</div>', 
                    unsafe_allow_html=True)
        
        tasks = db.get_tasks_by_status(status)
        
        if tasks:
            # Create sortable list items
            task_items = [f"{task['title']}" for task in tasks]
            
            # Use streamlit-sortables for drag and drop within column
            sorted_items = sort_items(
                task_items,
                multi_containers=False,
                direction="vertical",
                key=f"sort_{status}_{st.session_state.refresh_counter}"
            )
            
            # Display tasks with controls
            for task in tasks:
                with st.container():
                    st.markdown(f"""
                    <div class="task-card">
                        <strong style="color: #c4b5fd;">{task['title']}</strong><br>
                        <small style="color: #9ca3af;">{task['description']}</small>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Action buttons
                    btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 1])
                    
                    with btn_col1:
                        if status != "To Do":
                            if st.button("⬅️", key=f"prev_{task['id']}", help="Move left"):
                                prev_status = statuses[statuses.index(status) - 1]
                                db.update_task_status(task['id'], prev_status)
                                st.rerun()
                    
                    with btn_col2:
                        if st.button("🗑️", key=f"del_{task['id']}", help="Delete"):
                            db.delete_task(task['id'])
                            st.rerun()
                    
                    with btn_col3:
                        if status != "Done":
                            if st.button("➡️", key=f"next_{task['id']}", help="Move right"):
                                next_status = statuses[statuses.index(status) + 1]
                                db.update_task_status(task['id'], next_status)
                                st.rerun()
        else:
            st.info(f"No tasks in {status}")

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align: center; color: #9ca3af;">Built with ❤️ using Streamlit | UniFlow v1.0</p>',
    unsafe_allow_html=True
)
