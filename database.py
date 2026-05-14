

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8f3f9668eb114faa859bc53eae39a01e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzg3MzUwOTksInAiOnsicm9hIjp7Im5zIjpbIjAxOWUyNGRmLWE0MDEtNzZmZC05Y2M4LTg2MTRiN2VhMGZkNSJdfSwicnciOnsibnMiOlsiMDE5ZTI0ZGYtYTQwMS03NmZkLTljYzgtODYxNGI3ZWEwZmQ1Il19fSwicmlkIjoiOWFmODg4ZTYtNGZjMS00Y2I3LThjMGEtNDI3Yjg0ZTM0NGI4In0.3S14GNUy5oS1qu8qFq5xduvluA63ptm8t4M6a76ud8vWlEtZgRkpS58dDDwaTvhkT9d8Jgx-nVAS1CC4iYyhBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

