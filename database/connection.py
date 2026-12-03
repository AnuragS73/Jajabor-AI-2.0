import hashlib, json
import psycopg
from psycopg.types.json import Jsonb
from pgvector.psycopg import register_vector
from config import setting
from pathlib import Path

def connect():
    c = psycopg.connect(
        setting('DATABASE_URL'),
        connect_timeout=10,
        prepare_threshold=None
    )
    register_vector(c)
    return c