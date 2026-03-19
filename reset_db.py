from app.database import Base, engine
from app.models import Job

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
print("Database tables recreated successfully!")
