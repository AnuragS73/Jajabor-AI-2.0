import psycopg

import sys
from pathlib import Path

# Add project root to Python search path
sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

from config import setting


with psycopg.connect(setting('DATABASE_URL'), connect_timeout=10) as c:
    print(c.execute('SELECT current_database(), current_user, now()').fetchone())
