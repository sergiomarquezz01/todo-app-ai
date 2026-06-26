import { useState, useEffect } from 'react';
import axios from 'axios';

interface Task {
  id: number;
  title: string;
  completed: boolean;
}

function App() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [newTask, setNewTask] = useState('');

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    const res = await axios.get('http://localhost:8000/tasks');
    setTasks(res.data);
  };

  const addTask = async () => {
    if (!newTask.trim()) return;
    await axios.post('http://localhost:8000/tasks', { title: newTask });
    setNewTask('');
    fetchTasks();
  };

  const toggleTask = async (id: number, completed: boolean) => {
    await axios.put(`http://localhost:8000/tasks/${id}`, { completed: !completed, title: tasks.find(t => t.id === id)?.title });
    fetchTasks();
  };

  const deleteTask = async (id: number) => {
    await axios.delete(`http://localhost:8000/tasks/${id}`);
    fetchTasks();
  };

  return (
    <div style={{ padding: '2rem', maxWidth: '600px', margin: '0 auto' }}>
      <h1>Todo App (con IA)</h1>
      
      <div style={{ marginBottom: '1rem' }}>
        <input
          value={newTask}
          onChange={(e) => setNewTask(e.target.value)}
          placeholder="Nueva tarea..."
          style={{ padding: '0.5rem', width: '70%' }}
        />
        <button onClick={addTask} style={{ padding: '0.5rem 1rem' }}>Agregar</button>
      </div>

      <ul>
        {tasks.map(task => (
          <li key={task.id} style={{ display: 'flex', alignItems: 'center', gap: '1rem', margin: '0.5rem 0' }}>
            <input 
              type="checkbox" 
              checked={task.completed}
              onChange={() => toggleTask(task.id, task.completed)}
            />
            <span style={{ textDecoration: task.completed ? 'line-through' : 'none' }}>
              {task.title}
            </span>
            <button onClick={() => deleteTask(task.id)} style={{ marginLeft: 'auto', color: 'red' }}>Eliminar</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;