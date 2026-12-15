
import secrets
from pathlib import Path

from fastapi import FastAPI, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, RedirectResponse
from pydantic import BaseModel, HttpUrl
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from database import SessionLocal
from models import URL


app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent


# Static folder
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)


# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# URL validation
class URLRequest(BaseModel):
    url: HttpUrl


# Home page
@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


# Shorten URL
@app.post("/shorten")
def shorten_url(request: URLRequest, db: Session = Depends(get_db)):

    try:
        # Generate a unique short code
        while True:
            short_code = secrets.token_urlsafe(4)

            existing_url = db.query(URL).filter(
                URL.short_code == short_code
            ).first()

            if existing_url is None:
                break

        new_url = URL(
            original_url=str(request.url),
            short_code=short_code
        )

        db.add(new_url)
        db.commit()
        db.refresh(new_url)

        short_url = f"http://127.0.0.1:8000/{short_code}"

        return {
            "original_url": str(request.url),
            "short_code": short_code,
            "short_url": short_url
        }

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error. Please try again."
        )


# URL Statistics
@app.get("/stats/{short_code}")
def get_url_stats(short_code: str, db: Session = Depends(get_db)):

    try:
        url_data = db.query(URL).filter(
            URL.short_code == short_code
        ).first()

        if url_data is None:
            raise HTTPException(
                status_code=404,
                detail="Short URL not found"
            )

        return {
            "original_url": url_data.original_url,
            "short_code": url_data.short_code,
            "clicks": url_data.clicks,
            "created_at": url_data.created_at
        }

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error. Please try again."
        )


# Redirect URL and track clicks
@app.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):

    try:
        url_data = db.query(URL).filter(
            URL.short_code == short_code
        ).first()

        if url_data is None:
            raise HTTPException(
                status_code=404,
                detail="Short URL not found"
            )

        # Increase click count
        url_data.clicks += 1
        db.commit()

        return RedirectResponse(url=url_data.original_url)

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error. Please try again."
        )
