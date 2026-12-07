from app.database import get_db_connection

try:
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            result = cur.fetchone()
            print("PostgreSQL connection successful!")
            print(result[0])

except Exception as e:
    print("Database connection failed:")
    print(e)