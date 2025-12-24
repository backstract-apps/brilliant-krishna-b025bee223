

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7ed5d178ac0e4d47be9c5c7627b2d40f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1OTQxNjcsInAiOnsicm9hIjp7Im5zIjpbIjM4OTZkNzkzLTc2NjItNGNmYy05MTc1LWUwYjExYzczNWRjYiJdfSwicnciOnsibnMiOlsiMzg5NmQ3OTMtNzY2Mi00Y2ZjLTkxNzUtZTBiMTFjNzM1ZGNiIl19fSwicmlkIjoiNTk5MjQwNjItMWZhZS00NGRjLTk3YWUtYmE1ZmI5NTM0NmFmIn0.9NeQ-GfFAzMzYzokr9F4LcgffT4Lf4mvQZbdPqkByxLjA0IOt_Wvad3HbR59PqEHkqKWFuU-NejY81ORZrCnCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

