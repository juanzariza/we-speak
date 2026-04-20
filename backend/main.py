import os
import secrets
import json
from urllib.parse import urlencode, quote
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from typing import List
import httpx
from database import engine, get_db, Base, SessionLocal
from models import User, Lesson, LessonProgress, Quiz, QuizQuestion, QuizAttempt, Achievement, UserAchievement, AuthorizedTeacher, RoleChangeLog, Feedback, LearningLevel
from auth import get_password_hash, verify_password, create_access_token, decode_token
from chatbot import chatbot

# ── Google OAuth config ──
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "")
GOOGLE_REDIRECT_URI = os.getenv("GOOGLE_REDIRECT_URI", "http://localhost:8000/auth/google/callback")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "alnaranjo54@soy.sena.edu.co").strip().lower()

# In-memory CSRF state store (cleared on restart — fine for desktop/local use)
_oauth_states: set = set()

Base.metadata.create_all(bind=engine)

app = FastAPI(title="WE SPEAK API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def normalize_email(email: str) -> str:
    return email.strip().lower() if email else ""

def get_user_from_token(token: str, db: Session):
    """Extrae el user_id del token JWT y retorna el usuario."""
    if not token:
        raise HTTPException(status_code=401, detail="Token requerido")

    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Token inválido")

    user_id_sub = payload.get("sub")
    try:
        u_id = int(user_id_sub)
    except (TypeError, ValueError):
        raise HTTPException(status_code=401, detail="Token inválido")

    user = db.query(User).filter(User.id == u_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user

# ── Runtime migration ──
def migrate_db():
    from sqlalchemy import inspect, text
    inspector = inspect(engine)
    existing_cols = {col["name"] for col in inspector.get_columns("users")}
    
    with engine.begin() as conn:
        if "documento_tipo" not in existing_cols:
            conn.execute(text("ALTER TABLE users ADD COLUMN documento_tipo VARCHAR"))
        if "documento_numero" not in existing_cols:
            conn.execute(text("ALTER TABLE users ADD COLUMN documento_numero VARCHAR"))
        if "google_id" not in existing_cols:
            conn.execute(text("ALTER TABLE users ADD COLUMN google_id VARCHAR"))
        if "oauth_provider" not in existing_cols:
            conn.execute(text("ALTER TABLE users ADD COLUMN oauth_provider VARCHAR"))
    
    AuthorizedTeacher.__table__.create(engine, checkfirst=True)
    RoleChangeLog.__table__.create(engine, checkfirst=True)
    Feedback.__table__.create(engine, checkfirst=True)

def seed_admin_user():
    db = SessionLocal()
    try:
        admin_username = "anaranbl"
        admin_email = "alnaranjo54@soy.sena.edu.co"
        admin_password = "Colombia123"
        admin_documento = "1063274045"

        admin_user = db.query(User).filter(
            (func.lower(User.role) == "admin") |
            (func.lower(User.username) == admin_username.lower()) |
            (func.lower(User.email) == admin_email.lower())
        ).first()

        if not admin_user:
            admin_user = User(
                username=admin_username,
                email=admin_email,
                full_name="Ana Lucia Naranjo",
                role="admin",
                hashed_password=get_password_hash(admin_password),
                documento_tipo="CC",
                documento_numero=admin_documento
            )
            db.add(admin_user)
            db.commit()
        else:
            admin_user.role = "admin"
            db.commit()
    except Exception as e:
        print(f"❌ Error seed admin: {e}")
        db.rollback()
    finally:
        db.close()

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    full_name: str
    role: str = "estudiante"
    documento_tipo: str = "CC"
    documento_numero: str = ""

class UserLogin(BaseModel):
    identifier: str
    password: str

class ChatRequest(BaseModel):
    message: str
    user_id: int

class ChatResponse(BaseModel):
    response: str

class QuizAnswer(BaseModel):
    question_id: int
    answer: str

class QuizSubmission(BaseModel):
    quiz_id: int
    user_id: int
    answers: List[QuizAnswer]

class RecoverUsernameRequest(BaseModel):
    email: str

class RecoverPasswordRequest(BaseModel):
    email: str
    username: str
    new_password: str

class RecoverPasswordByEmailRequest(BaseModel):
    email: str
    new_password: str

class AuthorizeTeacherRequest(BaseModel):
    email: str
    full_name: str = ""
    institution: str = ""

class ChangeUserRoleRequest(BaseModel):
    new_role: str
    reason: str = ""

class FeedbackCreate(BaseModel):
    comment: str

def add_xp(user: User, xp: int, db: Session):
    user.xp += xp
    new_level = user.xp // 100 + 1
    if new_level > user.level:
        user.level = new_level
    db.commit()
    return user

@app.post("/register")
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    username_clean = user_data.username.strip()
    email_clean = user_data.email.strip().lower()
    
    existing = db.query(User).filter(
        (func.lower(User.username) == username_clean.lower()) |
        (func.lower(User.email) == email_clean)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Usuario o email ya registrado")

    new_user = User(
        username=username_clean,
        email=email_clean,
        full_name=user_data.full_name.strip(),
        role=user_data.role.lower() if user_data.role.lower() != "admin" else "estudiante",
        hashed_password=get_password_hash(user_data.password),
        documento_tipo=user_data.documento_tipo,
        documento_numero=user_data.documento_numero
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    welcome = db.query(Achievement).filter(Achievement.name == "Primeros Pasos").first()
    if welcome:
        db.add(UserAchievement(user_id=new_user.id, achievement_id=welcome.id))
        new_user.xp += welcome.xp_reward
        db.commit()
    
    token = create_access_token(data={"sub": new_user.id})
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": new_user.id,
            "role": new_user.role,
            "username": new_user.username,
            "full_name": new_user.full_name,
            "email": new_user.email,
        }
    }

@app.post("/login")
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    identifier = credentials.identifier.strip()
    user = db.query(User).filter(
        (func.lower(User.username) == identifier.lower()) |
        (func.lower(User.email) == identifier.lower()) |
        (User.documento_numero == identifier)
    ).first()

    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")

    user.last_login = datetime.utcnow()
    db.commit()
    
    token = create_access_token(data={"sub": user.id})
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "role": user.role,
            "username": user.username,
            "full_name": user.full_name,
            "email": user.email,
        }
    }

@app.get("/auth/google/login")
async def google_login():
    if not GOOGLE_CLIENT_ID:
        raise HTTPException(status_code=500, detail="Google OAuth no configurado")
    state = secrets.token_urlsafe(16)
    _oauth_states.add(state)
    params = {
        "client_id": GOOGLE_CLIENT_ID,
        "redirect_uri": GOOGLE_REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile",
        "state": state,
        "access_type": "offline",
        "prompt": "select_account",
    }
    return {"authorization_url": "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode(params)}

@app.get("/auth/google/callback")
async def google_callback(code: str, state: str, db: Session = Depends(get_db)):
    if state not in _oauth_states:
        return RedirectResponse(url=f"{FRONTEND_URL}?error=invalid_state")
    _oauth_states.discard(state)

    async with httpx.AsyncClient() as client:
        token_resp = await client.post("https://oauth2.googleapis.com/token", data={
            "code": code, "client_id": GOOGLE_CLIENT_ID, "client_secret": GOOGLE_CLIENT_SECRET,
            "redirect_uri": GOOGLE_REDIRECT_URI, "grant_type": "authorization_code",
        })
        userinfo = (await client.get("https://www.googleapis.com/oauth2/v2/userinfo", 
                                     headers={"Authorization": f"Bearer {token_resp.json().get('access_token')}"})).json()

    email = normalize_email(userinfo.get("email"))
    user = db.query(User).filter(func.lower(User.email) == email).first()
    if not user:
        role = "admin" if email == ADMIN_EMAIL else "estudiante"
        user = User(username=email.split("@")[0], email=email, role=role, google_id=userinfo.get("id"), oauth_provider="google")
        db.add(user)
        db.commit()
        db.refresh(user)

    token = create_access_token(data={"sub": user.id})
    return RedirectResponse(url=f"{FRONTEND_URL}?token={token}")

@app.get("/users/{user_id}")
def get_user_profile(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user: raise HTTPException(status_code=404)
    return {"username": user.username, "level": user.level, "xp": user.xp, "role": user.role}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    return {"response": chatbot.get_response(request.user_id, request.message)}

@app.get("/lessons")
def get_lessons(level: str = Query(None), db: Session = Depends(get_db)):
    """Get lessons, optionally filtered by learning level"""
    query = db.query(Lesson)

    if level:
        # Validar que el level sea uno de los valores válidos
        try:
            learning_level = LearningLevel[level.upper()]
            query = query.filter(Lesson.level == learning_level)
        except KeyError:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid level. Must be one of: {', '.join([l.value for l in LearningLevel])}"
            )

    lessons = query.order_by(Lesson.order).all()
    return [
        {
            "id": lesson.id,
            "title": lesson.title,
            "content": lesson.content,
            "audio_url": lesson.audio_url,
            "category": lesson.category,
            "level": lesson.level.value if lesson.level else "principiante",
            "module": lesson.module,
            "order": lesson.order,
            "created_at": lesson.created_at,
        }
        for lesson in lessons
    ]

@app.get("/levels")
def get_levels():
    """Get all available learning levels"""
    return {
        "levels": [
            {
                "name": level.value,
                "display_name": level.value.capitalize()
            }
            for level in LearningLevel
        ]
    }

@app.post("/lessons/{lesson_id}/complete")
def complete_lesson(lesson_id: int, user_id: int, db: Session = Depends(get_db)):
    """Mark a lesson as completed by a user"""
    # Verificar que la lección existe
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")

    # Verificar que el usuario existe
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Buscar o crear el registro de progreso
    lesson_progress = db.query(LessonProgress).filter(
        LessonProgress.user_id == user_id,
        LessonProgress.lesson_id == lesson_id
    ).first()

    if not lesson_progress:
        lesson_progress = LessonProgress(
            user_id=user_id,
            lesson_id=lesson_id,
            completed=True,
            completed_at=datetime.utcnow(),
            time_spent=0
        )
        db.add(lesson_progress)
    else:
        lesson_progress.completed = True
        lesson_progress.completed_at = datetime.utcnow()

    # Incrementar XP del usuario
    user.xp += 10
    user.level = (user.xp // 100) + 1

    db.commit()

    return {
        "message": "Lesson completed successfully",
        "user_id": user_id,
        "lesson_id": lesson_id,
        "new_xp": user.xp,
        "new_level": user.level
    }

def serialize_quiz_question(question: QuizQuestion) -> dict:
    return {
        "id": question.id,
        "question_type": question.question_type,
        "question": question.question,
        "options": {
            "a": question.option_a,
            "b": question.option_b,
            "c": question.option_c,
            "d": question.option_d,
        },
        "correct_answer": question.correct_answer,
        "points": question.points,
    }


def serialize_quiz_summary(quiz: Quiz) -> dict:
    return {
        "id": quiz.id,
        "title": quiz.title,
        "lesson_id": quiz.lesson_id,
        "questions_count": len(quiz.questions),
    }


def serialize_quiz_detail(quiz: Quiz) -> dict:
    return {
        "id": quiz.id,
        "title": quiz.title,
        "lesson_id": quiz.lesson_id,
        "questions": [serialize_quiz_question(q) for q in quiz.questions],
    }


@app.get("/quizzes")
def get_quizzes(db: Session = Depends(get_db)):
    quizzes = db.query(Quiz).all()
    return [serialize_quiz_summary(quiz) for quiz in quizzes]


@app.get("/quizzes/{quiz_id}")
def get_quiz(quiz_id: int, db: Session = Depends(get_db)):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz no encontrado")
    return serialize_quiz_detail(quiz)


@app.post("/quizzes/submit")
def submit_quiz(submission: QuizSubmission, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == submission.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    quiz = db.query(Quiz).filter(Quiz.id == submission.quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz no encontrado")

    score = 0
    total_possible = 0
    for q in quiz.questions:
        total_possible += q.points

    for ans in submission.answers:
        q = db.query(QuizQuestion).filter(QuizQuestion.id == ans.question_id).first()
        if q and q.correct_answer == ans.answer.lower():
            score += q.points

    xp_gained = score // 2
    add_xp(user, xp_gained, db)

    percentage = 0
    if total_possible > 0:
        percentage = int((score / total_possible) * 100)

    return {
        "score": score,
        "total": total_possible,
        "xp_gained": xp_gained,
        "percentage": percentage,
    }


@app.get("/users/{user_id}/achievements")
def get_user_achievements(user_id: int, db: Session = Depends(get_db)):
    uas = db.query(UserAchievement).filter(UserAchievement.user_id == user_id).all()
    return [{"name": db.query(Achievement).filter(Achievement.id == ua.achievement_id).first().name} for ua in uas]

@app.get("/me")
def get_me(token: str = Query(...), db: Session = Depends(get_db)):
    return get_user_from_token(token, db)

@app.post("/admin/authorize-teacher")
def authorize_teacher(req: AuthorizeTeacherRequest, token: str = Query(...), db: Session = Depends(get_db)):
    admin = get_user_from_token(token, db)
    if admin.role != "admin": raise HTTPException(status_code=403)
    auth = AuthorizedTeacher(email=req.email.lower(), authorized_by_admin=admin.id)
    db.add(auth)
    db.commit()
    return {"message": "ok"}

@app.on_event("startup")
def on_startup():
    migrate_db()
    seed_admin_user()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
    db = SessionLocal()
    if db.query(Achievement).count() == 0:
        db.add_all([Achievement(name="Primeros Pasos", description="Registro", icon="🎉", xp_reward=50)])
        db.commit()
    db.close()

@app.get("/")
def read_root():
    return {"status": "running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
