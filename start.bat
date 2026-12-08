@echo off
setlocal
start "GraphFormer API" powershell -NoExit -Command "python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000"
start "GraphFormer Web" powershell -NoExit -Command "npm run dev"
echo GraphFormer-XAI+ frontend and backend starting...
endlocal
