import sys
from pathlib import Path

import hashlib, json
import psycopg
from psycopg.types.json import Jsonb
from pgvector.psycopg import register_vector

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

from config import setting

def connect():
    c = psycopg.connect(
        setting('DATABASE_URL'),
        connect_timeout=10,
        prepare_threshold=None
    )
    register_vector(c)
    return c