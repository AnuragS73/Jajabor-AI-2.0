import sys
from pathlib import Path
import psycopg

# Add project root to Python search path
sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

from config import setting

def initialize():
    database_url = setting("DATABASE_URL")
    sql_folder = Path(__file__).resolve().parent / "sql"
    sql_files = sorted(sql_folder.glob("*.sql"))

    if not database_url:
        raise ValueError("DATABASE_URL is not configured.")

    if not sql_files:
        raise FileNotFoundError("No SQL files found.")

    try:
        with psycopg.connect(database_url) as conn:
            print("Database connection successful.\n")

            for sql_file in sql_files:
                print(f"Executing: {sql_file.name}")
                sql_query = sql_file.read_text(
                    encoding="utf-8"
                )
                conn.execute(sql_query)

                print(f"Successful: {sql_file.name}")

        print("\nDatabase initialization completed successfully.")

    except Exception as e:

        print(f"\nDatabase initialization failed: {e}")
        raise


if __name__ == "__main__":
    initialize()