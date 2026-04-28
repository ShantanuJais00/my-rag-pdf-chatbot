@echo off
echo Starting FastAPI Backend...
start cmd /k ".\venv\Scripts\activate && uvicorn backend.main:app --reload --port 8000"

echo Starting Streamlit Frontend...
start cmd /k ".\venv\Scripts\activate && streamlit run frontend/app.py"

echo Both services are starting up! 
echo FastAPI will be available at http://localhost:8000
echo Streamlit will be available at http://localhost:8501
