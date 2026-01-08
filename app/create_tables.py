from .database import Base, engine
from .models import Repository

Base.metadata.create_all(bind=engine)
print("Tables created successfully")
