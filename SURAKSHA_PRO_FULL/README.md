# SURAKSHA PRO — Website + Mobile App + Backend

A professional hackathon-ready full-stack starter:
- Public marketing website
- Citizen mobile app
- Emergency command center
- FastAPI backend
- SQLite database for local demo
- REST API
- WebSocket real-time incident alerts
- GPS emergency tracking
- Incident acknowledgement/dispatch/resolution
- Responder workflow

## Project structure

suraksha-pro/
├── website/
├── mobile/
├── command-center/
└── backend/

## Run backend

cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

API: http://localhost:8000
Docs: http://localhost:8000/docs

## Run website

cd website
npm install
npm run dev

## Run command center

cd command-center
npm install
npm run dev

## Run mobile app

cd mobile
npm install
npx expo start

Change mobile/src/config.js to your PC's LAN IP when using a physical phone.

## Important

This is a prototype. Verification is simulated. Police/emergency-service integration is not claimed. Production requires authorized integrations, secure identity verification, privacy/retention policies, role-based access, encrypted evidence handling, rate limiting, audit logging, abuse prevention and security testing.
