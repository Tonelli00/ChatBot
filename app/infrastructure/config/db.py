import os
from sqlalchemy import create_engine

url = os.getenv("DATABASE_URL")
if not url:
    raise RuntimeError("Falta configurar DATABASE_URL")

engine = create_engine(url, pool_pre_ping=True)
