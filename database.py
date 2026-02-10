

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b0195c3ed6924951972f1ca9868a77dd-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzA3MTc2MDcsInAiOnsicm9hIjp7Im5zIjpbImZjYWIxYWI0LWIzZWItNGQzMS05OTkyLWU4MDc4NjIwNzdmYSJdfSwicnciOnsibnMiOlsiZmNhYjFhYjQtYjNlYi00ZDMxLTk5OTItZTgwNzg2MjA3N2ZhIl19fSwicmlkIjoiNDI5OTcxM2UtMzlmMS00MDZkLThlYmYtMmQwODc5ZmY5NTI3In0.KsEG-QGeqpqlCXJPQpx87TuIH1fX_T-oV2OKdcmE98PhQIYu2ySryRy3fYAB4aVfCARFo9u_IwJ4dSHByQ23CA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

