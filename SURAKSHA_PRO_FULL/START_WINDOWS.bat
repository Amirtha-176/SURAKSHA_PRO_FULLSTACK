@echo off
echo SURAKSHA PRO
echo.
echo 1. Backend: cd backend ^&^& python -m venv .venv ^&^& .venv\Scripts\activate ^&^& pip install -r requirements.txt ^&^& uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
echo.
echo 2. Website: cd website ^&^& npm install ^&^& npm run dev
echo.
echo 3. Command Center: cd command-center ^&^& npm install ^&^& npm run dev
echo.
echo 4. Mobile: cd mobile ^&^& npm install ^&^& npx expo start
pause
