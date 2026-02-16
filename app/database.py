"""
Database setup for the video learning system.
Creates 4 tables: videos, questions, sessions, answers.
Follows the schema from Design section 2.2.
"""

import sqlite3
import os


# Database file path -- sits in the same folder as this file
DB_PATH = os.path.join(os.path.dirname(__file__), 'video_learning.db')


def get_db():
    """
    Get a database connection with row factory enabled.
    Row factory lets you access columns by name like a dictionary.
    Also turns on foreign key constraints -- they're off by default in SQLite.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # enables dict-like access
    conn.execute('PRAGMA foreign_keys = ON')  # enforce foreign key constraints
    return conn


def init_db():
    """
    Create all 4 tables if they don't exist yet.
    Safe to run multiple times -- won't overwrite existing data.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Videos table -- stores YouTube video metadata
    # youtube_id is UNIQUE so you can't add the same video twice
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

    # Questions table -- stores checkpoint questions for each video
    # CHECK constraint stops negative timestamps (doesn't make sense to have a checkpoint at -5 seconds)
    # Options field is NULL for short-answer questions, only used for MCQs
    # hint_text shown after first wrong attempt, worked_example after second wrong attempt
    # Multi-stage feedback helps students learn from mistakes instead of just seeing the answer
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS questions (
            question_id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id INTEGER NOT NULL,
            timestamp_seconds INTEGER NOT NULL CHECK (timestamp_seconds >= 0),
            question_text TEXT NOT NULL,
            correct_answer TEXT NOT NULL,
            feedback_text TEXT NOT NULL,
            hint_text TEXT NOT NULL,
            worked_example TEXT NOT NULL,
            question_type TEXT NOT NULL DEFAULT 'short_answer',
            options TEXT,
            FOREIGN KEY (video_id) REFERENCES videos(video_id)
        )
    ''')

    # Sessions table -- tracks each attempt at watching a video
    # score and end_time are NULL until the session is finished
    # completed is 0 or 1 (SQLite doesn't have a proper boolean type)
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

    # Answers table -- stores each individual answer within a session
    # is_correct is 0 or 1 (same as completed field in sessions)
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


if __name__ == '__main__':
    # If you run this file directly, it creates the database
    # Useful for testing the schema without having the full Flask app running
    init_db()
    print(f"Database initialised at {DB_PATH}")
