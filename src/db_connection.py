"""
db_connection.py
------------------
Single source of truth for connecting to the project's PostgreSQL
database. Every other script (load_to_postgres.py, eda_analysis.py, or
any ad-hoc notebook) should import from here instead of building its own
connection string — that way credentials live in exactly one place
(.env) and never get hardcoded or duplicated.
"""

import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=PROJECT_ROOT / ".env")

REQUIRED_VARS = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]


def _get_config() -> dict:
    config = {var: os.getenv(var) for var in REQUIRED_VARS}
    config["DB_SCHEMA"] = os.getenv("DB_SCHEMA", "public")
    missing = [var for var in REQUIRED_VARS if not config[var]]
    if missing:
        raise EnvironmentError(
            f"Missing required environment variable(s): {', '.join(missing)}. "
            f"Copy .env.example to .env in the project root and fill in your "
            f"PostgreSQL credentials."
        )
    return config


def get_engine() -> Engine:
    """SQLAlchemy engine — use for pandas.read_sql() / DataFrame.to_sql()."""
    cfg = _get_config()
    url = (f"postgresql+psycopg2://{cfg['DB_USER']}:{cfg['DB_PASSWORD']}"
           f"@{cfg['DB_HOST']}:{cfg['DB_PORT']}/{cfg['DB_NAME']}")
    return create_engine(url)


def get_connection():
    """Raw psycopg2 connection — use for DDL scripts / explicit cursors."""
    cfg = _get_config()
    return psycopg2.connect(
        host=cfg["DB_HOST"], port=cfg["DB_PORT"], dbname=cfg["DB_NAME"],
        user=cfg["DB_USER"], password=cfg["DB_PASSWORD"],
        options=f"-c search_path={cfg['DB_SCHEMA']},public",
    )


if __name__ == "__main__":
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT version();")
                print("Connection successful.")
                print(cur.fetchone()[0])
    except Exception as exc:
        print("Connection failed:", exc)