from datetime import date
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import Column, Float, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./studypulse.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class StudyLog(Base):
    __tablename__ = "study_logs"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String, nullable=False)
    topic = Column(String, nullable=False)
    hours = Column(Float, nullable=False)
    focus_score = Column(Integer, nullable=False)
    log_date = Column(String, nullable=False)


Base.metadata.create_all(bind=engine)


class StudyLogCreate(BaseModel):
    subject: str
    topic: str
    hours: float
    focus_score: int


app = FastAPI(title="StudyPulse API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/logs")
def get_logs():
    db = SessionLocal()
    try:
        logs = db.query(StudyLog).order_by(StudyLog.id.desc()).all()
        total_hours = round(sum(item.hours for item in logs), 2)
        return {
            "total_hours": total_hours,
            "total_logs": len(logs),
            "logs": [
                {
                    "id": item.id,
                    "subject": item.subject,
                    "topic": item.topic,
                    "hours": item.hours,
                    "focus_score": item.focus_score,
                    "log_date": item.log_date,
                }
                for item in logs
            ],
        }
    finally:
        db.close()


@app.post("/logs")
def create_log(payload: StudyLogCreate):
    db = SessionLocal()
    try:
        new_log = StudyLog(
            subject=payload.subject,
            topic=payload.topic,
            hours=payload.hours,
            focus_score=payload.focus_score,
            log_date=date.today().isoformat(),
        )
        db.add(new_log)
        db.commit()
        db.refresh(new_log)
        return {"id": new_log.id, "message": "Saved"}
    finally:
        db.close()
@app.delete("/logs/{log_id}")
def delete_log(log_id: int):
    db = SessionLocal()
    try:
        log = db.query(StudyLog).filter(StudyLog.id == log_id).first()
        if not log:
            return {"message": "Not found"}
        db.delete(log)
        db.commit()
        return {"message": "Deleted"}
    finally:
        db.close()
