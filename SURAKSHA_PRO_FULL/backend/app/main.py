from fastapi import FastAPI, Depends, HTTPException, Header, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import datetime
import secrets

from .database import Base, engine, get_db
from .models import User, Incident
from .realtime import hub

Base.metadata.create_all(bind=engine)
app = FastAPI(title="SURAKSHA PRO API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

tokens = {}

def auth(authorization, db):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Authentication required")
    uid = tokens.get(authorization[7:])
    user = db.get(User, uid) if uid else None
    if not user:
        raise HTTPException(401, "Invalid token")
    return user

def payload(i, u):
    return {
        "id": i.id, "code": i.code, "user": u.name, "user_id": u.id,
        "category": i.category, "severity": i.severity, "status": i.status,
        "latitude": i.latitude, "longitude": i.longitude, "accuracy": i.accuracy,
        "battery": i.battery, "started_at": i.started_at.isoformat(),
        "last_seen": i.last_seen.isoformat(),
        "resolved_at": i.resolved_at.isoformat() if i.resolved_at else None
    }

@app.get("/")
def root():
    return {"service": "SURAKSHA PRO", "status": "online"}

@app.post("/api/register")
def register(body: dict, db: Session = Depends(get_db)):
    phone = body.get("phone")
    name = body.get("name", "SURAKSHA User")
    role = body.get("role", "citizen")
    if not phone:
        raise HTTPException(400, "Phone is required")
    user = db.query(User).filter(User.phone == phone).first()
    if not user:
        user = User(name=name, phone=phone, role=role, verified=True)
        db.add(user); db.commit(); db.refresh(user)
    token = secrets.token_urlsafe(32)
    tokens[token] = user.id
    return {"token": token, "user": {"id": user.id, "name": user.name, "role": user.role, "verified": user.verified}}

@app.get("/api/incidents")
def incidents(authorization: str = Header(None), db: Session = Depends(get_db)):
    auth(authorization, db)
    rows = db.query(Incident, User).join(User, Incident.user_id == User.id).order_by(Incident.started_at.desc()).all()
    return [payload(i, u) for i, u in rows]

@app.post("/api/incidents/sos")
async def sos(body: dict, authorization: str = Header(None), db: Session = Depends(get_db)):
    user = auth(authorization, db)
    active = db.query(Incident).filter(Incident.user_id == user.id, Incident.status != "resolved").first()
    if active:
        return payload(active, user)
    code = "SR-" + datetime.utcnow().strftime("%Y%m%d-%H%M%S") + "-" + secrets.token_hex(2).upper()
    i = Incident(
        code=code, user_id=user.id, category=body.get("category","distress"),
        severity=body.get("severity","critical"),
        latitude=float(body["latitude"]), longitude=float(body["longitude"]),
        accuracy=body.get("accuracy"), battery=body.get("battery")
    )
    db.add(i); db.commit(); db.refresh(i)
    p = payload(i, user)
    await hub.broadcast({"type":"SOS","incident":p})
    return p

@app.post("/api/incidents/{incident_id}/location")
async def location(incident_id: int, body: dict, authorization: str = Header(None), db: Session = Depends(get_db)):
    user = auth(authorization, db)
    i = db.get(Incident, incident_id)
    if not i or i.user_id != user.id:
        raise HTTPException(404, "Incident not found")
    i.latitude=float(body["latitude"]); i.longitude=float(body["longitude"])
    i.accuracy=body.get("accuracy"); i.battery=body.get("battery"); i.last_seen=datetime.utcnow()
    db.commit()
    p=payload(i,user)
    await hub.broadcast({"type":"LOCATION","incident":p})
    return p

@app.patch("/api/incidents/{incident_id}/status")
async def status(incident_id: int, body: dict, authorization: str = Header(None), db: Session = Depends(get_db)):
    user=auth(authorization,db)
    if user.role not in ("responder","admin"):
        raise HTTPException(403,"Responder access required")
    i=db.get(Incident,incident_id)
    if not i: raise HTTPException(404,"Incident not found")
    i.status=body.get("status","acknowledged")
    if i.status=="resolved": i.resolved_at=datetime.utcnow()
    db.commit()
    u=db.get(User,i.user_id); p=payload(i,u)
    await hub.broadcast({"type":"STATUS","incident":p})
    return p

@app.websocket("/ws")
async def ws(websocket: WebSocket):
    await hub.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        hub.remove(websocket)
