from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas
from .database import engine, SessionLocal, Base
from .github_service import fetch_github_repo

# Create tables if not exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Showbay Backend API")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# =========================
# POST API: Add Repository (External API Integrated)
# =========================
@app.post("/repositories/", response_model=schemas.RepositoryCreate)
def create_repository(repo: schemas.RepositoryCreate, db: Session = Depends(get_db)):
    # Fetch real GitHub data
    github_data = fetch_github_repo(repo.owner, repo.repo_name)
    if github_data:
        repo.stars = github_data["stars"]
        repo.forks = github_data["forks"]
        repo.language = github_data["language"]
        repo.description = github_data["description"]
    else:
        # Optional: If GitHub repo not found, keep default values
        repo.stars = 0
        repo.forks = 0
        repo.language = ""
        repo.description = ""

    db_repo = models.Repository(
        owner=repo.owner,
        repo_name=repo.repo_name,
        stars=repo.stars,
        forks=repo.forks,
        language=repo.language,
        description=repo.description
    )
    db.add(db_repo)
    db.commit()
    db.refresh(db_repo)
    return db_repo

# =========================
# GET API: Fetch Repository by ID
# =========================
@app.get("/repositories/{repo_id}", response_model=schemas.RepositoryCreate)
def get_repository(repo_id: int, db: Session = Depends(get_db)):
    db_repo = db.query(models.Repository).filter(models.Repository.id == repo_id).first()
    if not db_repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    return db_repo

# =========================
# PUT API: Update Repository by ID
# =========================
@app.put("/repositories/{repo_id}", response_model=schemas.RepositoryCreate)
def update_repository(repo_id: int, repo: schemas.RepositoryCreate, db: Session = Depends(get_db)):
    db_repo = db.query(models.Repository).filter(models.Repository.id == repo_id).first()
    if not db_repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    db_repo.owner = repo.owner
    db_repo.repo_name = repo.repo_name
    db_repo.stars = repo.stars
    db_repo.forks = repo.forks
    db_repo.language = repo.language
    db_repo.description = repo.description
    
    db.commit()
    db.refresh(db_repo)
    return db_repo

# =========================
# DELETE API: Remove Repository by ID
# =========================
@app.delete("/repositories/{repo_id}")
def delete_repository(repo_id: int, db: Session = Depends(get_db)):
    db_repo = db.query(models.Repository).filter(models.Repository.id == repo_id).first()
    if not db_repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    db.delete(db_repo)
    db.commit()
    return {"detail": "Repository deleted successfully"}

# =========================
# TEST API: Home
# =========================
@app.get("/")
def home():
    return {"message": "FastAPI backend is running successfully"}
