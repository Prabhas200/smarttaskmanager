# smart Task Manager

Day 1 – Complete development environment setup
Day 1
 Estimated time: 3–4 hours

Today's objective is to prepare your computer and create the first working version of our application.

By the end of Day 1, you should have:
1. Installed all required development tools.
2. Created the project folder structure.
3. Created a Node.js backend.
4. Created a React frontend.
5. Created a Python FastAPI service.
6. Started all three applications.
7. Tested your first APIs.

Part A – Install the required software

We will use Windows and Visual Studio Code.
1. Visual Studio Code

Our primary code editor.
Download VS Code
2. Python 3.11 or newer

Python backend and AI development.
Download Python
3. Node.js LTS

JavaScript backend and frontend tooling.
Download Node.js
4. Git

Version control and GitHub integration.
Download Git
5. MongoDB

Our application's database. We will use MongoDB Atlas initially.
Create MongoDB Atlas account
6. Postman

Test backend APIs.
Download Postman
VS Code extensions
Open VS Code → Extensions → Search and install:
- Python
- Pylance
- Python Debugger
- ESLint
- Prettier
- MongoDB for VS Code


Part B – Verify installations


Open Windows PowerShell.

Run these commands individually:

Check Python
python --version
Expected example:
Python 3.11.x
Check Node.js
node -v
Check npm
npm -v
Check Git
git --version
If a command is not recognized, check your installation and Windows PATH configuration. Restart PowerShell after installing software.


Part C – Create your project folder


Open PowerShell and run:
mkdir SmartTaskManager
cd SmartTaskManager

mkdir backend
mkdir frontend
mkdir ai-service
mkdir docs

Our folder structure will eventually look like this:

SmartTaskManager/
 backend/
src/

controllers/

models/

routes/

middleware/

server.js
 frontend/
src/

components/

pages/

services/
 ai-service/
app/

main.py

requirements.txt
 docs/

Open the project in VS Code:
code .

If code is not recognized, open VS Code manually and choose File → Open Folder → SmartTaskManager.

6. Day 1 coding – Build the Node.js backend

Our first objective is to create a backend server.

Step 1: Initialize the Node.js application
In PowerShell:
cd backend
npm init -y

What does npm init -y do?
- npm is Node Package Manager.
- init initializes a new Node.js project.
- -y accepts the default configuration automatically.
It creates:
package.json
This file contains project information and dependency details.

Step 2: Install dependencies
Run:
npm install express cors dotenv
npm install --save-dev nodemon
Understand these packages:
Package	Purpose
Express	Build backend APIs
CORS	Configure cross-origin requests
dotenv	Load environment variables
Nodemon	Automatically restart server during development
Step 3: Create your first backend file
Create:

backend/server.js

Write this code:

const express = require("express");
const cors = require("cors");
require("dotenv").config();

const app = express();

app.use(cors());
app.use(express.json());

const PORT = process.env.PORT || 5000;

// Welcome route
app.get("/", (req, res) => {
    res.json({
        message: "Smart Task Manager API is running!"
    });
});

// Health check route
app.get("/api/health", (req, res) => {
    res.status(200).json({
        success: true,
        service: "Node.js Backend",
        status: "Healthy"
    });
});

// Start server
app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});

Step 4: Understand every important line
1. Import Express
const express = require("express");
Express is a framework that helps us build web servers and APIs.

2. Create an application
const app = express();
This creates our Express application.

3. Enable JSON
app.use(express.json());
This allows the application to read JSON request bodies.

For example:
{
  "taskName": "Learn Python",
  "priority": "High"
}
4. Create an API route
app.get("/", (req, res) => {
    res.json({
        message: "Smart Task Manager API is running!"
    });
});
Understand:
- app.get() creates a GET endpoint.
- / is the endpoint path.
- req represents the incoming request.
- res represents the response.
- res.json() returns JSON data.
5. Start the server
app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});
This starts our backend server.
Step 5: Add a development command
Open backend/package.json.

Inside its existing "scripts" section, configure:
"scripts": {
  "start": "node server.js",
  "dev": "nodemon server.js"
}
Do not replace the rest of the package.json file.
Step 6: Run your backend
In PowerShell, inside backend:
npm run dev
Expected output:
Server running on port 5000
Open your browser:
Test your backend homepageTest your backend health APIExpected health response:
{
  "success": true,
  "service": "Node.js Backend",
  "status": "Healthy"
}
Milestone 1
 You have built and started your first backend API!
7. Day 1 coding – Build the React frontend
Now we need an interface where users can interact with the application.
Step 1: Create React using Vite
Open a second PowerShell terminal.

Go to the root folder:
cd SmartTaskManager
If you are already inside the project root, don't run the command again.

Create React:
npm create vite@latest frontend -- --template react
Go into frontend:
cd frontend
npm install
Step 2: Start React
npm run dev

Vite will show a local URL, usually:
Open your React application
vite
  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help

  Shortcuts
  press r + enter to restart the server
  press u + enter to show server url
  press o + enter to open in browser
  press c + enter to clear console
  press q + enter to quit


Step 3: Understand React
React is a JavaScript library used to build user interfaces.

For example:
function App() {
    return (
        <h1>Welcome to Smart Task Manager</h1>
    );
}

export default App;
This is a React component.

A component is a reusable part of a user interface.
Step 4: Build your first application screen
Open:

frontend/src/App.jsx

Replace its contents with:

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

Step 5: Add CSS
Open frontend/src/App.css:

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f4f6f9;
}

.container {
    max-width: 800px;
    margin: 60px auto;
    padding: 30px;
    background: white;
    border-radius: 12px;
}

h1 {
    color: #1d3557;
}

.task-form {
    display: flex;
    gap: 10px;
    margin: 25px 0;
}

input {
    flex: 1;
    padding: 12px;
    border: 1px solid #ccc;
    border-radius: 6px;
}

button {
    padding: 12px 20px;
    background: #2563eb;
    color: white;
    border: none;
    border-radius: 6px;
    cursor: pointer;
}

.task {
    display: flex;
    justify-content: space-between;
    padding: 15px;
    margin-top: 10px;
    background: #eef2ff;
    border-radius: 6px;
}

Step 6: Test the application
1. Open React in your browser.
2. Enter Learn Python.
3. Click Add Task.
4. Enter Learn React.
5. Click Add Task again.
You should see both tasks displayed.

Milestone 2
 You have created your first interactive React application.
Understand the React concepts
Code	Meaning
useState	Stores component state
setTask	Updates input state
onChange	Handles input changes
onClick	Handles button clicks
map()	Displays a list
key	Identifies each list item
return	Renders the component UI
Important: At this stage, tasks are only stored in React memory. Refreshing the browser will remove them. We will connect them to MongoDB through our backend in a later lesson.
8. Day 1 coding – Build the Python FastAPI service
Now we start Python backend development.

Our Python service will eventually provide:
- Project analytics.
- Task completion statistics.
- Delay prediction.
- AI-generated task summaries.
- Intelligent task recommendations.
Step 1: Open a third PowerShell terminal
Go to your project:
cd SmartTaskManager
cd ai-service
Step 2: Create a virtual environment
Run:
python -m venv venv
What is a virtual environment?

It creates an isolated Python environment for your project.

For example:
- Project 1 can use one set of packages.
- Project 2 can use another set.
- Their dependencies won't automatically interfere.
Activate it:
.\venv\Scripts\Activate.ps1
If PowerShell blocks activation, run:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Then activate again.

You should see (venv) in your terminal.
Step 3: Install Python packages
python -m pip install --upgrade pip
pip install fastapi uvicorn
Step 4: Create main.py
from fastapi import FastAPIapp = FastAPI(    title="Smart Task Manager AI Service",    description="Python analytics and AI backend",    version="1.0.0")@app.get("/")def home():    return {        "message": "Welcome to Python AI Service"    }@app.get("/health")def health():    return {        "success": True,        "service": "Python FastAPI",        "status": "Healthy"    }@app.get("/analyze")def analyze_tasks():    return {        "total_tasks": 10,        "completed_tasks": 6,        "pending_tasks": 4,        "completion_percentage": 60    }
Step 5: Run the Python application
uvicorn main:app --reload --port 8000
Expected output indicates the server is running on port 8000.

Open:
- Python homepage
- Python health API
- FastAPI interactive documentation
Milestone 3
 You now have your first Python API running.
Step 6: Save your dependencies
With your Python virtual environment activated:
pip freeze > requirements.txt
Your Python project now has a dependency list.

9. Day 1 – Run all three applications together

You should now have three separate terminal windows.
Terminal 1 – Node.js
Port 5000
cd SmartTaskManager/backend
npm run dev
Terminal 2 – React
Port 5173
cd SmartTaskManager/frontend
npm run dev
Terminal 3 – Python
Port 8000
cd SmartTaskManager/ai-service
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload --port 8000
Your applications are now running independently.
Day 1 application checklist
React frontend
5173
Open React applicationNode.js backend
5000
Open Node.js health endpointPython backend
8000
Open Python API documentation


To Finish Checking Port 8000 click your browser's address bar and add /health and /docs to the end of the URL


10. Day 1 – Practical exercises
Now I want you to practice independently.

Try solving these before looking at the solutions.
Exercise 1: Node.js API
Create an endpoint:
GET /api/welcome
It should return:
{
  "message": "Welcome to Smart Task Manager",
  "developer": "Your Name"
}
Solution:

Add this to server.js:
app.get("/api/welcome", (req, res) => {
    res.json({
        message: "Welcome to Smart Task Manager",
        developer: "Your Name"
    });
});
Exercise 2: React
Add a new task with these details:
- Task name: Learn JavaScript.
- Status: In Progress.
- Priority: High.
Solution:

Change the task object inside addTask():
{
    id: Date.now(),
    name: task,
    status: "In Progress",
    priority: "High"
}
You can also update the task display:
<div className="task" key={item.id}>
    <span>{item.name}</span>
    <span>{item.status}</span>
    <span>{item.priority}</span>
</div>
Exercise 3: Python
Create a new endpoint:
GET /tasks
Expected response:
{
  "tasks": [
    "Learn Python",
    "Learn React",
    "Learn Node.js"
  ]
}
Solution:

Add this to main.py:
@app.get("/tasks")def get_tasks():    return {        "tasks": [            "Learn Python",            "Learn React",            "Learn Node.js"        ]    }
Exercise 4: Python calculation
Create a function that calculates task completion percentage.

Formula:
\[
\text{Completion} =
\frac{\text{Completed Tasks}}{\text{Total Tasks}}\times100
\]
Solution:
def calculate_completion(completed, total):    if total == 0:        return 0    return (completed / total) * 100print(calculate_completion(8, 10))
Expected output:
80.0
11. Day 1 – Four-year-experience interview preparation
Even though you are learning from zero, we will prepare you to understand how experienced developers explain their work.

Today, concentrate on these interview questions.
Python interview questions
Q1. What is Python?

Python is a high-level, interpreted, general-purpose programming language. It supports object-oriented, procedural and functional programming and is widely used in backend development, automation, data science and AI.

Q2. What is a virtual environment?

A virtual environment is an isolated Python environment that allows us to manage dependencies separately for each project.

Q3. What is FastAPI?

FastAPI is a modern Python framework used to develop APIs. It supports asynchronous programming, automatic API documentation, request validation and type hints.
JavaScript and Node.js interview questions
Q4. What is Node.js?

Node.js is a JavaScript runtime that allows JavaScript to execute outside the browser. It is commonly used to develop scalable backend applications and APIs.

Q5. What is Express.js?

Express.js is a lightweight Node.js web framework used to build REST APIs, handle HTTP requests, implement middleware and manage routing.

Q6. What is middleware?

Middleware is a function that executes during the request-response cycle. It can validate requests, authenticate users, log activity and handle errors.
React interview questions
Q7. What is React?

React is a JavaScript library used to build component-based user interfaces.

Q8. What is useState?

useState is a React Hook that allows functional components to store and update state.

Q9. What is the difference between props and state?
- Props are inputs passed from a parent component to a child component.
- State is data managed within a component and updated through state setters.
Database and architecture questions
Q10. What is MongoDB?

MongoDB is a NoSQL document database that stores data in BSON documents and supports flexible document structures.

Q11. What is a REST API?

A REST API is an interface that allows applications to communicate using HTTP methods such as GET, POST, PUT, PATCH and DELETE.

Q12. Why use both Python and Node.js in one application?

Node.js can handle core application operations, while Python can provide specialized machine learning and AI services. They communicate through APIs, allowing each service to use the technology best suited to its responsibilities.
12. How to explain Project 1 in an interview
Eventually, after completing the project, you should be able to give an explanation like this:
Sample project explanation

"I developed a full-stack Smart Task Management System using React, Node.js, Express, MongoDB and Python FastAPI.

The application supports user authentication, role-based access control, project creation, task assignment, status tracking and performance analytics.

I implemented REST APIs using Express and integrated Python microservices for analytics and AI capabilities.

The frontend was developed using reusable React components, and MongoDB was used to manage application data.

I also worked on API testing, automated testing, containerization and cloud deployment.

The objective was to develop a scalable application that improves team productivity and provides intelligent project insights."
 Copy explanation
Important: This is our eventual target explanation. Only claim features, technologies and deployment work that you have actually implemented and tested.
13. Day 1 – Git and GitHub
We also need to start building your professional GitHub portfolio.

Inside your main project folder:
git init
Create .gitignore in the root directory:
node_modules/
venv/
.env
__pycache__/
*.pyc
dist/
Then run:
git add .
git commit -m "Day 1: Initialize Smart Task Manager"
When you create a new GitHub repository named SmartTaskManager, connect it:
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
Replace the URL with your actual GitHub repository URL.

Never commit passwords, API keys, database credentials or .env files.
14. Your daily learning schedule
Use this structure for your 3–4 hours each day.
Time	Activity
30 minutes	Theory and concepts
90 minutes	Coding from scratch
45 minutes	Practical exercises
30 minutes	Debugging and testing
15 minutes	Interview preparation
15 minutes	Revision and GitHub
15. Complete Project 1 weekly roadmap
Here is what comes next.
Project 1 – 14-day development plan
1. Day 1 – Environment and application setup
   
   React, Node.js, Python and FastAPI.
   Current lesson
2. Day 2 – Python fundamentals
   
   Variables, data types, conditions, loops, functions and data structures. Start building Python task-management logic.
3. Day 3 – Advanced Python basics
   
   OOP, classes, constructors, inheritance, exception handling and modules.
4. Day 4 – JavaScript fundamentals
   
   Variables, functions, arrays, objects, promises, async/await and ES6.
5. Day 5 – React fundamentals
   
   Components, JSX, props, state, events, hooks and forms.
6. Day 6 – Node.js and Express
   
   Routing, middleware, controllers, REST APIs and error handling.
7. Day 7 – MongoDB
   
   Database setup, collections, documents, CRUD operations and Mongoose.
8. Day 8 – Authentication
   
   Registration, login, password hashing, JWT and protected routes.
9. Day 9 – Project and task APIs
   
   Create, read, update, delete and assign tasks.
10. Day 10 – Frontend integration
    
    Connect React to backend APIs using Axios or fetch.
11. Day 11 – Dashboard development
    
    Charts, filtering, search and task analytics.
12. Day 12 – Python service integration
    
    Connect FastAPI to the application and develop analytics endpoints.
13. Day 13 – Testing and security
    
    API testing, validation, authorization and error handling.
14. Day 14 – Deployment and interview preparation
    
    Docker, deployment, GitHub documentation and complete project explanation.
This is an intensive schedule. If you need more time to understand a topic, we will extend the relevant day rather than skip it.
16. Day 1 final assignment
Complete the following before moving to Day 2.
Day 1 completion tracker
0/11 completed
[ ] Install Python, Node.js, Git and VS Code
[ ] Create SmartTaskManager project folder
[ ] Initialize Node.js backend
[ ] Create and run Express server on port 5000
[ ] Create React frontend on port 5173
[ ] Build Add Task functionality in React
[ ] Create Python virtual environment
[ ] Build FastAPI service on port 8000
[ ] Test all three applications
[ ] Complete the four practical exercises
[ ] Create GitHub repository and commit Day 1 work
Submit my progress
17. How we will track your progress
For every project, we will track five levels:
1. Beginner: You understand the code and can reproduce it.
2. Developer: You can build features independently.
3. Intermediate: You can debug, optimize and integrate services.
4. Advanced: You can design scalable, secure applications.
5. Interview-ready: You can explain architecture, trade-offs, implementation and production issues.
My expectation is that you eventually become comfortable building applications without needing step-by-step instructions for every line.

Your immediate task: Complete Day 1 and send me your progress. If you encounter an error, share the exact PowerShell error or screenshot. We will debug it together before moving forward.

Our next lesson is Day 2: Python Fundamentals from Zero – Variables, Data Types, Conditions, Loops, Functions and Building the Smart Task Manager's Python Logic.
Ad
Ad options
Learn more