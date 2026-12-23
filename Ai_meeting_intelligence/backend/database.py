import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_NAME = os.path.join(BASE_DIR, "meeting.db")

print("Database Location:", DATABASE_NAME)


# ----------------------------------
# Create Meetings Table
# ----------------------------------
def create_table():

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meetings(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            transcript TEXT NOT NULL,
            summary TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    conn.commit()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    print("Tables:", cursor.fetchall())

    conn.close()

    print("Meetings table created successfully!")


# ----------------------------------
# Create Users Table
# ----------------------------------
def create_user_table():

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

    print("Users table created successfully!")


# ----------------------------------
# Save User
# ----------------------------------
def save_user(name, email, password):

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users(name,email,password)
        VALUES(?,?,?)
    """, (name, email, password))

    conn.commit()
    conn.close()

    print("User Registered Successfully")


# ----------------------------------
# Get User By Email
# ----------------------------------
def get_user_by_email(email):

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM users
        WHERE email=?
    """, (email,))

    user = cursor.fetchone()

    conn.close()

    return user


# ----------------------------------
# Save Meeting
# ----------------------------------
def save_meeting(user_id, filename, transcript, summary):

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO meetings
        (user_id, filename, transcript, summary)
        VALUES (?, ?, ?, ?)
    """, (
        user_id,
        filename,
        transcript,
        summary
    ))

    conn.commit()
    conn.close()

    print("Meeting Saved Successfully")


# ----------------------------------
# Get Meetings of One User
# ----------------------------------
def get_meetings(user_id):

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM meetings
        WHERE user_id=?
        ORDER BY id DESC
    """, (user_id,))

    meetings = cursor.fetchall()

    conn.close()

    return meetings


# ----------------------------------
# Delete Meeting
# ----------------------------------
def delete_meeting(meeting_id):

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM meetings
        WHERE id=?
    """, (meeting_id,))

    conn.commit()
    conn.close()