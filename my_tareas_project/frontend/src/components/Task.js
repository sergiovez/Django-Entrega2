import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import axios from 'axios';

const Task = () => {
  const { taskId } = useParams();
  const [task, setTask] = useState(null);

  useEffect(() => {
    axios.get(`http://localhost:8000/api/tasks/${taskId}/`)
      .then(res => setTask(res.data))
      .catch(err => console.log(err));
  }, [taskId]);

  if (!task) return <p>Cargando...</p>;

  return (
    <div className="container mt-4">
      <h2>{task.title}</h2>
      <p>{task.description}</p>
      <p>Lista: {task.tasklist_name}</p>
      <p>Asignado a: {task.assigned_to_username}</p>
      <p>Prioridad: {task.priority_display}</p>
      <p>Due date: {task.due_date}</p>
      <div>
        Tags: {task.tags.map(tag => (
          <span key={tag.id} className="badge bg-primary me-1">{tag.name}</span>
        ))}
      </div>
    </div>
  );
};

export default Task;
