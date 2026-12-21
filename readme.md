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