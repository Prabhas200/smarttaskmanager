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




 Day 1, you should have:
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
backend/server.js

 Run your backend In PowerShell, inside backend: npm run dev
Expected output:
Server running on port 5000



Build the React frontend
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


Vite will show a local URL
  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help

  Shortcuts
  press r + enter to restart the server
  press u + enter to show server url
  press o + enter to open in browser
  press c + enter to clear console
  press q + enter to quit



Build your first application screen
Open:

frontend/src/App.jsx
frontend/src/App.css:

Test the application
1. Open React in your browser.
2. Enter Learn Python.
3. Click Add Task.
4. Enter Learn React.
5. Click Add Task again.
You should see both tasks displayed.


Build the Python FastAPI service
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
Run the Python application
uvicorn main:app --reload --port 8000


Expected output indicates the server is running on port 8000.
Save your dependencies
With your Python virtual environment activated:
pip freeze > requirements.txt


To Finish Checking Port 8000 click your browser's address bar and add /health and /docs to the end of the URL
