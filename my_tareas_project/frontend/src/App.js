import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import BoardList from './components/BoardList';
import TaskList from './components/TaskList';
import Task from './components/Task';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<BoardList />} />
        <Route path="/boards/:boardId/tasklists" element={<TaskList />} />
        <Route path="/tasks/:taskId" element={<Task />} />
      </Routes>
    </Router>
  );
}

export default App;
