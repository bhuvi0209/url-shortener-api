from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
 
from app.database import engine, get_db, Base
from app import models, schemas, utils
 
# This line creates the 'urls' table in the database if it doesn't exist yet.
# It reads the shape from models.py.
Base.metadata.create_all(bind=engine)
 
app = FastAPI(title="URL Shortener API")
 
# In a real deployment this would be your actual domain, e.g. "https://short.ly"
BASE_URL = "http://localhost:8000"
 
 
@app.post("/shorten", response_model=schemas.URLResponse)
def shorten_url(request: schemas.URLCreateRequest, db: Session = Depends(get_db)):
    """
    POST /shorten
    ---------------
    1. Client sends: {"url": "https://example.com/some/very/long/path"}
    2. We generate a random short code.
    3. We check the database to make sure that code isn't already taken
       (extremely unlikely, but we're careful).
    4. We save the (short_code -> original_url) pair.
    5. We return the short URL to the client.
    """
    original_url = str(request.url)
 
    # Keep generating a code until we find one that's not already used
    short_code = utils.generate_short_code()
    while db.query(models.URL).filter(models.URL.short_code == short_code).first():
        short_code = utils.generate_short_code()
 
    db_entry = models.URL(short_code=short_code, original_url=original_url)
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
 
    return schemas.URLResponse(
        original_url=db_entry.original_url,
        short_code=db_entry.short_code,
        short_url=f"{BASE_URL}/{db_entry.short_code}",
    )
 
 
@app.get("/{short_code}")
def redirect_to_original(short_code: str, db: Session = Depends(get_db)):
    """
    GET /{short_code}
    -------------------
    1. Someone visits http://localhost:8000/aZ9kD1 in their browser.
    2. FastAPI captures 'aZ9kD1' as short_code automatically from the URL path.
    3. We look it up in the database.
    4. If found -> redirect the browser to the original long URL.
       If not found -> return a 404 error.
    """
    db_entry = db.query(models.URL).filter(models.URL.short_code == short_code).first()
 
    if not db_entry:
        raise HTTPException(status_code=404, detail="Short URL not found")
 
    return RedirectResponse(url=db_entry.original_url)
 
 
@app.get("/")
def root():
    return {"message": "URL Shortener API. POST /shorten to create a short link."}