import sqlite3

DATABASE_PATH = "student_support.db"

with sqlite3.connect(DATABASE_PATH) as connection:

    columns = [
        row[1]
        for row in connection.execute(
            "PRAGMA table_info(support_cases)"
        ).fetchall()
    ]

    if "last_updated_at" not in columns:
        connection.execute(
            "ALTER TABLE support_cases "
            "ADD COLUMN last_updated_at DATETIME"
        )
        print("Column added successfully!")
    else:
        print("Column already exists!")

print("Database check completed.")
