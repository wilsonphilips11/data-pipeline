from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from urllib.parse import urlparse
import os
import dlt


def parse_database_url(database_url: str):
    parsed = urlparse(database_url)

    return {
        "database": parsed.path.lstrip("/"),
        "username": parsed.username,
        "password": parsed.password,
        "host": parsed.hostname,
        "port": parsed.port or 5432,
    }


DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set")


engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

creds = parse_database_url(DATABASE_URL)

pipeline = dlt.pipeline(
    pipeline_name="customer_pipeline",
    dataset_name="public",
    destination=dlt.destinations.postgres(credentials=creds),
)
