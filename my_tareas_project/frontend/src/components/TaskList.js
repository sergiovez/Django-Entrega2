import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import axios from 'axios';
import { DragDropContext, Droppable, Draggable } from 'react-beautiful-dnd';

const TaskList = () => {
  const { boardId } = useParams();
  const [tasklists, setTasklists] = useState([]);

  useEffect(() => {
    axios.get(`http://localhost:8000/api/tasklists/?board=${boardId}`)
      .then(res => setTasklists(res.data))
      .catch(err => console.log(err));
  }, [boardId]);

  const handleDragEnd = (result) => {
    if (!result.destination) return;

    const sourceListId = result.source.droppableId;
    const destListId = result.destination.droppableId;
    const taskId = result.draggableId;

    axios.patch(`http://localhost:8000/api/tasks/${taskId}/`, {
      tasklist: destListId
    }).then(() => {
      // refrescar tareas después de mover
      axios.get(`http://localhost:8000/api/tasklists/?board=${boardId}`)
        .then(res => setTasklists(res.data));
    });
  };

  return (
    <DragDropContext onDragEnd={handleDragEnd}>
      <div className="d-flex gap-4">
        {tasklists.map(list => (
          <Droppable droppableId={list.id.toString()} key={list.id}>
            {(provided) => (
              <div 
                className="border p-2"
                ref={provided.innerRef}
                {...provided.droppableProps}
                style={{ minWidth: '250px' }}
              >
                <h4>{list.name}</h4>
                {list.tasks.map((task, index) => (
                  <Draggable draggableId={task.id.toString()} index={index} key={task.id}>
                    {(provided) => (
                      <div 
                        className="card mb-2 p-2"
                        ref={provided.innerRef}
                        {...provided.draggableProps}
                        {...provided.dragHandleProps}
                      >
                        {task.title}
                      </div>
                    )}
                  </Draggable>
                ))}
                {provided.placeholder}
              </div>
            )}
          </Droppable>
        ))}
      </div>
    </DragDropContext>
  );
};

export default TaskList;
