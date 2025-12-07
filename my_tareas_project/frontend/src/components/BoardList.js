import React, { useEffect, useState } from "react";
import API from "../api/api";
import TaskList from "./TaskList";

export default function BoardList() {
  const [boards, setBoards] = useState([]);

  useEffect(() => {
    API.get("boards/").then(res => setBoards(res.data));
  }, []);

  return (
    <div>
      <h2>Mis Tableros</h2>
      {boards.map(board => (
        <div key={board.id}>
          <h3>{board.name}</h3>
          <TaskList boardId={board.id} />
        </div>
      ))}
    </div>
  );
}
