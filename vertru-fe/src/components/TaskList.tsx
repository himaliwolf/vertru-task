import React from "react";
import "./TaskList.css";

interface TaskData {
  task_id: string;
}

interface TaskListProps {
  tasks: TaskData[];
  onTaskSelect?: (taskId: string) => void;
  loading?: string | null;
}

const TaskList: React.FC<TaskListProps> = ({
  tasks,
  onTaskSelect,
  loading,
}) => {
  if (tasks.length === 0) {
    return (
      <div className="task-list-container">
        <h3>Task IDs</h3>
        <div className="empty-state">
          <p>No tasks yet</p>
        </div>
      </div>
    );
  }

  const handleTaskClick = (taskId: string) => {
    if (onTaskSelect && !loading) {
      onTaskSelect(taskId);
    }
  };

  return (
    <div className="task-list-container">
      <h3>Task IDs ({tasks.length})</h3>
      <div className="task-list">
        {tasks.map((task, index) => (
          <div
            key={task.task_id || index}
            className={`task-item ${loading === task.task_id ? "loading" : ""}`}
            onClick={() => handleTaskClick(task.task_id)}
          >
            <div className="task-header">
              <span className="task-id">{task.task_id}</span>
              {loading === task.task_id && (
                <span className="loading-indicator">Loading...</span>
              )}
            </div>
            <div className="task-subtitle">Click to view results</div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default TaskList;
