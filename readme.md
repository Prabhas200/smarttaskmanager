# SmartTask AI

An intelligent task and project management system
built using MERN, Python, FastAPI, ML and AI.

## Technology Stack

- React
- Node.js
- Express.js
- MongoDB (planned)
- Python
- FastAPI
- Machine Learning (planned)
- Generative AI (planned)

## Development Status

Day 1: Application environment and service setup.

## Services

- Frontend: http://localhost:5173
- Backend: http://localhost:5000
- Python Service: http://localhost:8000

## Run Frontend

cd frontend
npm install
npm run dev

## Run Backend

cd backend
npm install
npm run dev

## Run Python Service

cd ai-service
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000



## Day 2 - Python Task Management

### Implemented Features

- Task creation
- Task retrieval
- Task updates
- Task deletion
- Task completion
- Case-insensitive search
- Priority filtering
- Task analytics
- Input validation
- Basic automated testing

### Run Python Task Manager

cd ai-service
python task_manager.py

### Run Tests

python -m unittest discover -s tests -v

### Current Limitations

- Tasks are stored in memory.
- Data is lost when the application exits.
- Authentication is not implemented yet.
- Database integration is planned.