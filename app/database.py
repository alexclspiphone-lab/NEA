import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(__file__), 'video_learning.db')


def get_db():
    """Get a database connection with row factory enabled."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create all four tables if they don't already exist."""
    conn = get_db()
    cursor = conn.cursor()

    # Videos table -- stores YouTube video metadata
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS videos (
            video_id INTEGER PRIMARY KEY AUTOINCREMENT,
            youtube_id TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            channel_name TEXT NOT NULL,
            url TEXT NOT NULL,
            date_added TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Questions table -- each question belongs to a video
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS questions (
            question_id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id INTEGER NOT NULL,
            timestamp_seconds INTEGER NOT NULL CHECK(timestamp_seconds >= 0),
            question_text TEXT NOT NULL,
            correct_answer TEXT NOT NULL,
            feedback_text TEXT NOT NULL,
            question_type TEXT NOT NULL DEFAULT 'short_answer',
            options TEXT,
            FOREIGN KEY (video_id) REFERENCES videos(video_id)
        )
    ''')

    # Sessions table -- one row per attempt at watching a video
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sessions (
            session_id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id INTEGER NOT NULL,
            start_time TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            end_time TEXT,
            score INTEGER,
            total_questions INTEGER NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (video_id) REFERENCES videos(video_id)
        )
    ''')

    # Answers table -- one row per question answered in a session
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS answers (
            answer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            student_answer TEXT NOT NULL,
            is_correct INTEGER NOT NULL,
            answered_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (session_id) REFERENCES sessions(session_id),
            FOREIGN KEY (question_id) REFERENCES questions(question_id)
        )
    ''')

    conn.commit()
    conn.close()
    print("Database initialised successfully -- all 4 tables created.")


if __name__ == '__main__':
    init_db()
