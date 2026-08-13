from sqlalchemy import text

from app.database.database import engine


try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))

        print("\nConnected Successfully\n")
        print(result.fetchone())

except Exception as e:
    print(e)
