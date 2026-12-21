// function App() {
//   return (
//     <div>
//       <h1>SmartTask AI</h1>

//       <h2>Smart Task Management System</h2>

//       <p>Welcome to our full stack application.</p>

//       <button>Create Task</button>
//     </div>
//   );
// }

// export default App;









import { useEffect, useState } from "react";

function App() {
  const [backendStatus, setBackendStatus] =
    useState("Checking...");

  const [pythonStatus, setPythonStatus] =
    useState("Checking...");

  useEffect(() => {
    fetch("http://localhost:5000/api/health")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Backend request failed");
        }

        return response.json();
      })
      .then((data) => {
        setBackendStatus(data.message);
      })
      .catch(() => {
        setBackendStatus("Backend is unavailable");
      });

    fetch("http://localhost:8000/api/health")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Python request failed");
        }

        return response.json();
      })
      .then((data) => {
        setPythonStatus(data.message);
      })
      .catch(() => {
        setPythonStatus("Python service is unavailable");
      });
  }, []);

  return (
    <div>
      <h1>SmartTask AI</h1>

      <h2>System Status Dashboard</h2>

      <p>Frontend: React is working</p>

      <p>Backend: {backendStatus}</p>

      <p>Python: {pythonStatus}</p>
    </div>
  );
}

export default App;