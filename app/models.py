from sqlalchemy import Column, Integer, String
from .database import Base

class Repository(Base):
    __tablename__ = "repositories"
    
    id = Column(Integer, primary_key=True, index=True)
    owner = Column(String, index=True)
    repo_name = Column(String, index=True)
    stars = Column(Integer)
    forks = Column(Integer)
    language = Column(String)
    description = Column(String)
