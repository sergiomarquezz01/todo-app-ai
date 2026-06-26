from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3
from typing import List, Optional

app = FastAPI(title="Todo App - Desarrollada con IA")

# CORS para que el frontend pueda conectar
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Temporalmente, luego lo restringimos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Task(BaseModel):
    id: Optional[int] = None
    title: str
    completed: bool = False

# Inicializar DB
def init_db():
    conn = sqlite3.connect("tasks.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            completed BOOLEAN DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.get("/tasks", response_model=List[Task])
def get_tasks():
    conn = sqlite3.connect("tasks.db")
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return [{"id": t[0], "title": t[1], "completed": bool(t[2])} for t in tasks]

@app.post("/tasks", response_model=Task)
def create_task(task: Task):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.execute("INSERT INTO tasks (title, completed) VALUES (?, ?)", 
                         (task.title, task.completed))
    task.id = cursor.lastrowid
    conn.commit()
    conn.close()
    return task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    conn = sqlite3.connect("tasks.db")
    conn.execute("UPDATE tasks SET title=?, completed=? WHERE id=?", 
                (task.title, task.completed, task_id))
    conn.commit()
    conn.close()
    return {"message": "Task updated"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    conn = sqlite3.connect("tasks.db")
    conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return {"message": "Task deleted"}