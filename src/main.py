from fastapi import FastAPI, Depends, HTTPException, status
from schemas import UserCreate, UserResponse, Token
from fastapi.security import OAuth2PasswordRequestForm
from contextlib import asynccontextmanager
from database import engine, Base, get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from models import User
from auth import (
    verify_password,
    create_access_token,
    get_current_user,
    hash_password
)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/", status_code=status.HTTP_200_OK, tags=["General"])
def home():
    return {"message": "API running successfully"}

@app.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED, tags=["Auth"])
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.scalars(select(User).filter_by(email=user.email)).first()

    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    password_hash = hash_password(user.password)

    new_user = User(email=user.email, hashed_password=password_hash)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login", response_model=Token, status_code=status.HTTP_200_OK, tags=["Auth"])
def login(email_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

    # OAuth2PasswordRequestForm uses "username" by standard,
    # but in this API we authenticate using email.
    user = db.scalars(select(User).filter_by(email=email_data.username)).first()

    if not user or not verify_password(email_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me", status_code=status.HTTP_200_OK, tags=["Protected"])
def get_current_user_profile(current_user: User = Depends(get_current_user)):
    return {"message": f"Welcome back {current_user.email}!"}