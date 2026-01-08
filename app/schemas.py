from pydantic import BaseModel

class RepositoryCreate(BaseModel):
    owner: str
    repo_name: str
    stars: int = 0
    forks: int = 0
    language: str = ""
    description: str = ""
