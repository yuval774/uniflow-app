import sqlite3
from datetime import datetime
from typing import List, Dict, Optional

DB_NAME = "uniflow.db"

def get_connection():
    """Create and return a database connection."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database and create tables if they don't exist."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create tasks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create grades table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS grades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL,
            grade REAL NOT NULL,
            credits INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()

# ============= TASK CRUD OPERATIONS =============

def add_task(title: str, description: str = "", status: str = "To Do") -> int:
    """Add a new task to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, description, status) VALUES (?, ?, ?)",
        (title, description, status)
    )
    task_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return task_id

def get_tasks_by_status(status: str) -> List[Dict]:
    """Get all tasks with a specific status."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE status = ? ORDER BY created_at DESC", (status,))
    tasks = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return tasks

def get_all_tasks() -> List[Dict]:
    """Get all tasks."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
    tasks = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return tasks

def update_task_status(task_id: int, new_status: str):
    """Update the status of a task."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET status = ? WHERE id = ?", (new_status, task_id))
    conn.commit()
    conn.close()

def delete_task(task_id: int):
    """Delete a task from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

# ============= GRADE CRUD OPERATIONS =============

def add_grade(course_name: str, grade: float, credits: int) -> int:
    """Add a new grade to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO grades (course_name, grade, credits) VALUES (?, ?, ?)",
        (course_name, grade, credits)
    )
    grade_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return grade_id

def get_all_grades() -> List[Dict]:
    """Get all grades."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM grades ORDER BY created_at DESC")
    grades = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return grades

def delete_grade(grade_id: int):
    """Delete a grade from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM grades WHERE id = ?", (grade_id,))
    conn.commit()
    conn.close()

def calculate_gpa() -> float:
    """Calculate the weighted GPA from all grades."""
    grades = get_all_grades()
    if not grades:
        return 0.0
    
    total_points = sum(grade['grade'] * grade['credits'] for grade in grades)
    total_credits = sum(grade['credits'] for grade in grades)
    
    if total_credits == 0:
        return 0.0
    
    # Return GPA on a 4.0 scale (assuming 100-point scale conversion)
    weighted_avg = total_points / total_credits
    return round(weighted_avg, 2)
