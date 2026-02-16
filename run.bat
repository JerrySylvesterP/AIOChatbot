@echo off
echo Starting AI Chatbot System...
start cmd /k "cd backend && python app.py"
timeout /t 6
start cmd /k "cd frontend && streamlit run chat_ui.py"
