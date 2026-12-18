
import { useState } from "react";
import "./App.css";

function App() {
    const [task, setTask] = useState("");

    const [tasks, setTasks] = useState([]);

    function addTask() {
        if (task.trim() === "") {
            alert("Please enter a task");
            return;
        }

        setTasks([
            ...tasks,
            {
                id: Date.now(),
                name: task,
                status: "To Do"
            }
        ]);

        setTask("");
    }

    return (
        <div className="container">
            <h1>Smart Task Manager</h1>

            <p>Manage your daily work efficiently.</p>

            <div className="task-form">
                <input
                    type="text"
                    placeholder="Enter your task"
                    value={task}
                    onChange={(e) =>
                        setTask(e.target.value)
                    }
                />

                <button onClick={addTask}>
                    Add Task
                </button>
            </div>

            <h2>My Tasks</h2>

            {tasks.length === 0 ? (
                <p>No tasks available.</p>
            ) : (
                tasks.map((item) => (
                    <div className="task" key={item.id}>
                        <span>{item.name}</span>
                        <span>{item.status}</span>
                    </div>
                ))
            )}
        </div>
    );
}

export default App;
