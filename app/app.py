"""
Flask application for the video learning system.
Entry point for all routes -- handles video entry, question creation, playback, and progress.
Stage 2: Video entry and storage (home page routes only, others are stubs).
"""

from flask import Flask, render_template, request, redirect, url_for, jsonify
import re
import urllib.request
import json
import sqlite3
from database import init_db, get_db


app = Flask(__name__)


def extract_youtube_id(url):
    """
    Extract the 11-character YouTube video ID from a URL.
    Supports youtube.com/watch?v=..., youtu.be/..., and youtube.com/embed/...
    Returns None if not a valid YouTube URL or if ID can't be found.
    """
    # Three patterns to handle -- watch URLs, short URLs, and embed URLs
    patterns = [
        r'youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})',  # standard watch URL
        r'youtu\.be/([a-zA-Z0-9_-]{11})',              # short URL
        r'youtube\.com/embed/([a-zA-Z0-9_-]{11})'      # embed URL
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)  # group(1) is the ID from the parentheses

    # if none of the patterns matched, it's not a valid YouTube URL
    return None


def get_video_metadata(youtube_id):
    """
    Fetch video title and channel name from YouTube using the oEmbed API.
    This doesn't need an API key, which makes it perfect for this project.
    Returns a tuple: (title, channel_name) or fallback values if the API fails.
    """
    oembed_url = f'https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={youtube_id}&format=json'

    try:
        # urllib.request is in the standard library -- no external packages needed
        with urllib.request.urlopen(oembed_url) as response:
            data = json.loads(response.read().decode())
            title = data.get('title', 'Unknown Title')
            channel_name = data.get('author_name', 'Unknown Channel')
            return title, channel_name
    except Exception as e:
        # If the API call fails for any reason, fall back to safe defaults
        # This could happen if the video doesn't exist or if there's no internet
        print(f"Failed to fetch metadata: {e}")
        return 'Unknown Title', 'Unknown Channel'


@app.route('/', methods=['GET', 'POST'])
def home():
    """
    Home page -- shows list of previously added videos and handles new video submissions.
    GET: render the page with the video list
    POST: process a YouTube URL, save the video, redirect to question creation
    """
    if request.method == 'POST':
        # Student submitted a YouTube URL
        video_url = request.form.get('video_url', '').strip()

        # Validation step 1: make sure they actually entered something
        if not video_url:
            return render_template('home.html', videos=get_video_list(), error='Please enter a YouTube URL')

        # Validation step 2: extract the YouTube ID
        youtube_id = extract_youtube_id(video_url)
        if not youtube_id:
            return render_template('home.html', videos=get_video_list(), error='Invalid YouTube URL. Please use a link like youtube.com/watch?v=... or youtu.be/...')

        # Fetch metadata from YouTube (title and channel name)
        title, channel_name = get_video_metadata(youtube_id)

        # Save to database (handle duplicates gracefully)
        conn = get_db()
        cursor = conn.cursor()

        try:
            # Try to insert -- if youtube_id already exists, UNIQUE constraint will fail
            cursor.execute('''
                INSERT INTO videos (youtube_id, title, channel_name, url)
                VALUES (?, ?, ?, ?)
            ''', (youtube_id, title, channel_name, video_url))
            conn.commit()

            # Get the video_id that was just created
            video_id = cursor.lastrowid
            conn.close()

            # Redirect to question creation page for this video
            return redirect(url_for('create', video_id=video_id))

        except sqlite3.IntegrityError:
            # Video already exists -- just redirect to its question creation page
            cursor.execute('SELECT video_id FROM videos WHERE youtube_id = ?', (youtube_id,))
            video_id = cursor.fetchone()['video_id']
            conn.close()
            return redirect(url_for('create', video_id=video_id))

    # GET request -- just show the home page with the list of videos
    return render_template('home.html', videos=get_video_list(), error=None)


def get_video_list():
    """
    Get all videos with their best completed session score.
    Uses a LEFT JOIN so videos with no sessions still appear in the list.
    Returns a list of video rows (each row is dict-like due to row_factory).
    """
    conn = get_db()
    cursor = conn.cursor()

    # Query from Design 2.2 -- gets videos with their best score from completed sessions
    cursor.execute('''
        SELECT v.video_id, v.youtube_id, v.title, v.channel_name,
               MAX(s.score) as best_score, s.total_questions
        FROM videos v
        LEFT JOIN sessions s ON v.video_id = s.video_id AND s.completed = 1
        GROUP BY v.video_id
        ORDER BY v.date_added DESC
    ''')

    videos = cursor.fetchall()
    conn.close()
    return videos


# --- STUB ROUTES (pages not built yet) ---

@app.route('/create/<int:video_id>', methods=['GET', 'POST'])
def create(video_id):
    """Question creation page for the given video."""
    return f'Question creation page for video {video_id}'


@app.route('/watch/<int:video_id>')
def watch(video_id):
    """Video player page with checkpoint system."""
    return f'Watch page for video {video_id}'


@app.route('/summary/<int:session_id>')
def summary(session_id):
    """Session summary page after completing all checkpoints."""
    return f'Summary page for session {session_id}'


@app.route('/progress')
def progress():
    """Progress tracking dashboard across all sessions."""
    return 'Progress tracking page'


# --- App runner ---

if __name__ == '__main__':
    # Initialize the database on startup (creates tables if they don't exist)
    init_db()

    # Run Flask in debug mode for development
    # Port 5001 because 5000 is often taken by macOS AirPlay
    app.run(debug=True, port=5001)
