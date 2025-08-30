import { useState } from "react";
import "./App.css";
import FileUpload from "./components/FileUpload";
import TaskList from "./components/TaskList";

interface TaskData {
  task_id: string;
}

function App() {
  const [tasks, setTasks] = useState<TaskData[]>([]);
  const [selectedResult, setSelectedResult] = useState<any>(null);
  const [loading, setLoading] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleUploadSuccess = (data: any) => {
    console.log("Upload successful:", data);

    // Add the new task to the list
    if (data && data.task_id) {
      const newTask: TaskData = {
        task_id: data.task_id,
      };

      setTasks((prevTasks) => [newTask, ...prevTasks]);
    }
  };

  const handleUploadError = (error: string) => {
    console.error("Upload error:", error);
  };

  const handleTaskSelect = async (taskId: string) => {
    setLoading(taskId);
    setError(null);
    setSelectedResult(null);

    try {
      const response = await fetch(
        `http://localhost:8000/api/v1/results/${taskId}`
      );
      if (!response.ok) {
        throw new Error(
          `Failed to fetch results: ${response.status} ${response.statusText}`
        );
      }

      const result = await response.json();
      console.log(result);
      setSelectedResult(result);
      console.log(selectedResult);
    } catch (err) {
      const errorMessage =
        err instanceof Error ? err.message : "Failed to fetch results";
      setError(errorMessage);
    } finally {
      setLoading(null);
    }
  };

  return (
    <>
      <div className="card">
        <h2>File Upload & Extract</h2>
        <FileUpload
          onUploadSuccess={handleUploadSuccess}
          onUploadError={handleUploadError}
          extractEndpoint="http://localhost:8000/api/v1/extract"
        />

        <TaskList
          tasks={tasks}
          onTaskSelect={handleTaskSelect}
          loading={loading}
        />

        {/* Results Display Section */}
        {error && (
          <div className="results-section error">
            <h3>Error</h3>
            <p>{error}</p>
          </div>
        )}

        {selectedResult && (
          <div className="results-section">
            <h3>Task Results</h3>
            <pre className="json-display">
              {JSON.stringify(selectedResult, null, 2)}
            </pre>
          </div>
        )}
      </div>
    </>
  );
}

export default App;
