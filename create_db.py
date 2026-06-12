import pymysql
from app.core.config import settings

def create_database():
    connection = pymysql.connect(
        host=settings.MYSQL_HOST,
        user=settings.MYSQL_USER,
        password=settings.MYSQL_PASSWORD,
        port=settings.MYSQL_PORT
    )
    cursor = connection.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {settings.MYSQL_DATABASE}")
    connection.commit()
    cursor.close()
    connection.close()

if __name__ == "__main__":
    create_database()
    print("Database created successfully or already exists.")
