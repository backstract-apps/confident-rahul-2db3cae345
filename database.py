

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7fc07a30e66e4476985bbb4e1774124b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU3MjUzOTIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ3MTdiLTBmMDEtNzM0ZS04MTcwLWY0YWE0NmNjOGE2NCJdfSwicnciOnsibnMiOlsiMDE5ZDcxN2ItMGYwMS03MzRlLTgxNzAtZjRhYTQ2Y2M4YTY0Il19fSwicmlkIjoiYmVkOWI0YmItMmIxMi00NzVhLTlmYjEtMDFhYzRjMjZkYjkyIn0.3HMkUHf_oyYehA0maKAYRW_9YYmIc4njz_waKc1os-IsHBpTnKH8RbvoJyYim_mJCWrLhHJ9Vd7Nbxj1PmigBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

