from backend.app.database import get_connection

try:
    connection = get_connection()
    print("PostgreSQL Connected Successfully!")
    connection.close()

except Exception as error:
    print("Database Connection Failed:", error)