from flask import Flask, render_template, request, redirect, url_for, jsonify
from database import get_db, init_db
import re
import json

app = Flask(__name__)


def extract_youtube_id(url):
    """Extract the 11-character YouTube video ID from various URL formats."""
    # Pattern for youtube.com/watch?v=XXXXXXXXXXX
    match = re.search(r'(?:youtube\.com/watch\?v=)([\w-]{11})', url)
    if match:
        return match.group(1)

    # Pattern for youtu.be/XXXXXXXXXXX
    match = re.search(r'(?:youtu\.be/)([\w-]{11})', url)
    if match:
        return match.group(1)

    # Pattern for youtube.com/embed/XXXXXXXXXXX
    match = re.search(r'(?:youtube\.com/embed/)([\w-]{11})', url)
    if match:
        return match.group(1)

    return None


def get_video_title(youtube_id):
    """Try to get the video title using yt-dlp. Falls back to a placeholder."""
    try:
        import yt_dlp
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'skip_download': True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f'https://www.youtube.com/watch?v={youtube_id}', download=False)
            return info.get('title', 'Untitled Video'), info.get('channel', 'Unknown Channel')
    except Exception:
        return None, None


def normalise_answer(text):
    """Clean up an answer string for comparison -- lowercase, trim, strip punctuation."""
    text = text.lower().strip()
    punctuation = '.!?,'
    while len(text) > 0 and text[-1] in punctuation:
        text = text[:-1]
    return text


# ---- HTML PAGE ROUTES ----

@app.route('/', methods=['GET', 'POST'])
def home():
    db = get_db()
    error = None

    if request.method == 'POST':
        url = request.form.get('url', '').strip()

        if not url:
            error = 'Please enter a YouTube URL.'
        else:
            youtube_id = extract_youtube_id(url)
            if not youtube_id:
                error = 'Please enter a valid YouTube URL.'
            else:
                # Check if this video already exists
                existing = db.execute(
                    'SELECT video_id FROM videos WHERE youtube_id = ?',
                    (youtube_id,)
                ).fetchone()

                if existing:
                    db.close()
                    return redirect(url_for('create', video_id=existing['video_id']))

                # Try to get the video title from YouTube
                title, channel = get_video_title(youtube_id)
                if title is None:
                    title = 'Untitled Video'
                    channel = 'Unknown Channel'

                db.execute(
                    'INSERT INTO videos (youtube_id, title, channel_name, url) VALUES (?, ?, ?, ?)',
                    (youtube_id, title, channel, url)
                )
                db.commit()

                video = db.execute(
                    'SELECT video_id FROM videos WHERE youtube_id = ?',
                    (youtube_id,)
                ).fetchone()
                db.close()
                return redirect(url_for('create', video_id=video['video_id']))

    # Get all videos with their question counts and best scores
    videos = db.execute('''
        SELECT v.video_id, v.youtube_id, v.title, v.channel_name,
               COUNT(DISTINCT q.question_id) as question_count,
               MAX(CASE WHEN s.completed = 1 THEN s.score ELSE NULL END) as best_score,
               MAX(CASE WHEN s.completed = 1 THEN s.total_questions ELSE NULL END) as best_total
        FROM videos v
        LEFT JOIN questions q ON v.video_id = q.video_id
        LEFT JOIN sessions s ON v.video_id = s.video_id
        GROUP BY v.video_id
        ORDER BY v.date_added DESC
    ''').fetchall()

    db.close()
    return render_template('home.html', videos=videos, error=error)


@app.route('/create/<int:video_id>', methods=['GET', 'POST'])
def create(video_id):
    db = get_db()
    error = None
    success = None

    video = db.execute(
        'SELECT * FROM videos WHERE video_id = ?', (video_id,)
    ).fetchone()

    if not video:
        db.close()
        return redirect(url_for('home'))

    if request.method == 'POST':
        timestamp = request.form.get('timestamp', '').strip()
        question_text = request.form.get('question_text', '').strip()
        correct_answer = request.form.get('correct_answer', '').strip()
        feedback_text = request.form.get('feedback_text', '').strip()
        question_type = request.form.get('question_type', 'short_answer')
        options = request.form.get('options', '').strip()

        # Validation
        if not timestamp:
            error = 'Please enter a timestamp.'
        elif not timestamp.isdigit():
            error = 'Timestamp must be a number (in seconds).'
        elif int(timestamp) < 0:
            error = 'Timestamp cannot be negative.'
        elif not question_text:
            error = 'Question cannot be empty.'
        elif len(question_text) > 1000:
            error = 'Question is too long (max 1000 characters).'
        elif not correct_answer:
            error = 'Correct answer cannot be empty.'
        elif len(correct_answer) > 500:
            error = 'Correct answer is too long (max 500 characters).'
        elif not feedback_text:
            error = 'Feedback cannot be empty.'
        elif len(feedback_text) > 1000:
            error = 'Feedback is too long (max 1000 characters).'
        elif question_type == 'mcq':
            option_list = [o.strip() for o in options.split(',') if o.strip()]
            if len(option_list) < 2:
                error = 'MCQ needs at least 2 options (comma-separated).'
            elif correct_answer not in option_list:
                error = 'The correct answer must be one of the MCQ options.'
            elif len(option_list) != len(set(option_list)):
                error = 'MCQ options must be unique.'

        if not error:
            db.execute(
                '''INSERT INTO questions
                   (video_id, timestamp_seconds, question_text, correct_answer,
                    feedback_text, question_type, options)
                   VALUES (?, ?, ?, ?, ?, ?, ?)''',
                (video_id, int(timestamp), question_text, correct_answer,
                 feedback_text, question_type,
                 options if question_type == 'mcq' else None)
            )
            db.commit()
            success = 'Question saved!'

    # Get existing questions for this video
    questions = db.execute(
        'SELECT * FROM questions WHERE video_id = ? ORDER BY timestamp_seconds ASC',
        (video_id,)
    ).fetchall()

    db.close()
    return render_template('create.html', video=video, questions=questions,
                           error=error, success=success)


@app.route('/watch/<int:video_id>')
def watch(video_id):
    db = get_db()

    video = db.execute(
        'SELECT * FROM videos WHERE video_id = ?', (video_id,)
    ).fetchone()

    if not video:
        db.close()
        return redirect(url_for('home'))

    # Count questions for this video
    question_count = db.execute(
        'SELECT COUNT(*) as count FROM questions WHERE video_id = ?',
        (video_id,)
    ).fetchone()['count']

    if question_count == 0:
        db.close()
        return redirect(url_for('create', video_id=video_id))

    # Create a new session
    db.execute(
        'INSERT INTO sessions (video_id, total_questions, completed) VALUES (?, ?, 0)',
        (video_id, question_count)
    )
    db.commit()

    session = db.execute(
        'SELECT last_insert_rowid() as session_id'
    ).fetchone()
    session_id = session['session_id']

    db.close()
    return render_template('watch.html', video=video,
                           session_id=session_id, question_count=question_count)


@app.route('/summary/<int:session_id>')
def summary(session_id):
    db = get_db()

    session = db.execute(
        '''SELECT s.*, v.title, v.youtube_id
           FROM sessions s
           JOIN videos v ON s.video_id = v.video_id
           WHERE s.session_id = ?''',
        (session_id,)
    ).fetchone()

    if not session:
        db.close()
        return redirect(url_for('home'))

    # Get all answers with question details -- ordered by timestamp
    answers = db.execute(
        '''SELECT q.question_text, q.correct_answer, q.feedback_text,
                  q.timestamp_seconds, a.student_answer, a.is_correct
           FROM answers a
           JOIN questions q ON a.question_id = q.question_id
           WHERE a.session_id = ?
           ORDER BY q.timestamp_seconds ASC''',
        (session_id,)
    ).fetchall()

    # Calculate percentage
    total = session['total_questions']
    score = session['score'] if session['score'] is not None else 0
    percentage = round((score / total) * 100) if total > 0 else 0

    db.close()
    return render_template('summary.html', session=session, answers=answers,
                           percentage=percentage)


@app.route('/progress')
def progress():
    db = get_db()

    # Get all completed sessions grouped by video
    sessions = db.execute(
        '''SELECT s.score, s.total_questions, s.start_time,
                  v.title, v.video_id, v.youtube_id
           FROM sessions s
           JOIN videos v ON s.video_id = v.video_id
           WHERE s.completed = 1
           ORDER BY s.start_time DESC'''
    ).fetchall()

    # Build progress data using a dictionary -- keyed by video_id
    video_progress = {}

    for session in sessions:
        vid = session['video_id']
        if vid not in video_progress:
            video_progress[vid] = {
                'title': session['title'],
                'video_id': vid,
                'youtube_id': session['youtube_id'],
                'attempts': 0,
                'best_percentage': 0,
                'latest_percentage': 0
            }

        total = session['total_questions']
        score = session['score'] if session['score'] else 0
        percentage = round((score / total) * 100) if total > 0 else 0

        video_progress[vid]['attempts'] += 1

        # First one we see is the latest (query ordered by start_time DESC)
        if video_progress[vid]['attempts'] == 1:
            video_progress[vid]['latest_percentage'] = percentage

        if percentage > video_progress[vid]['best_percentage']:
            video_progress[vid]['best_percentage'] = percentage

    # Sort weakest-first so videos that need work show up at the top
    progress_list = sorted(video_progress.values(),
                           key=lambda x: x['best_percentage'])

    db.close()
    return render_template('progress.html', progress=progress_list)


# ---- API ROUTES (JSON, called by JavaScript via AJAX) ----

@app.route('/api/checkpoints/<int:video_id>')
def get_checkpoints(video_id):
    db = get_db()

    checkpoints = db.execute(
        '''SELECT question_id, timestamp_seconds, question_text,
                  correct_answer, feedback_text, question_type, options
           FROM questions
           WHERE video_id = ?
           ORDER BY timestamp_seconds ASC''',
        (video_id,)
    ).fetchall()

    # Convert to list of dicts for JSON
    result = []
    for cp in checkpoints:
        result.append({
            'question_id': cp['question_id'],
            'timestamp_seconds': cp['timestamp_seconds'],
            'question_text': cp['question_text'],
            'feedback_text': cp['feedback_text'],
            'question_type': cp['question_type'],
            'options': cp['options'].split(',') if cp['options'] else None
        })

    db.close()
    return jsonify(result)


@app.route('/api/submit-answer', methods=['POST'])
def submit_answer():
    data = request.get_json()

    session_id = data.get('session_id')
    question_id = data.get('question_id')
    student_answer = data.get('student_answer', '').strip()

    if not student_answer:
        return jsonify({'error': 'Answer cannot be empty.'}), 400

    if len(student_answer) > 500:
        return jsonify({'error': 'Answer is too long.'}), 400

    db = get_db()

    # Look up the correct answer from the database
    question = db.execute(
        'SELECT correct_answer, feedback_text, question_type FROM questions WHERE question_id = ?',
        (question_id,)
    ).fetchone()

    if not question:
        db.close()
        return jsonify({'error': 'Question not found.'}), 404

    # Evaluate the answer
    correct_answer = question['correct_answer']
    question_type = question['question_type']
    feedback_text = question['feedback_text']

    if question_type == 'mcq':
        is_correct = 1 if student_answer == correct_answer else 0
    else:
        # Short answer -- normalise both strings before comparing
        cleaned_student = normalise_answer(student_answer)
        cleaned_correct = normalise_answer(correct_answer)
        is_correct = 1 if cleaned_student == cleaned_correct else 0

    # Save the answer to the database immediately
    db.execute(
        '''INSERT INTO answers (session_id, question_id, student_answer, is_correct)
           VALUES (?, ?, ?, ?)''',
        (session_id, question_id, student_answer, is_correct)
    )
    db.commit()

    if is_correct:
        response = {
            'is_correct': True,
            'feedback': 'Correct!'
        }
    else:
        response = {
            'is_correct': False,
            'correct_answer': correct_answer,
            'feedback': feedback_text
        }

    db.close()
    return jsonify(response)


@app.route('/api/complete-session', methods=['POST'])
def complete_session():
    data = request.get_json()
    session_id = data.get('session_id')

    db = get_db()

    # Calculate the final score using the SUM trick from Design 2.2
    result = db.execute(
        '''SELECT COUNT(*) AS total_answered,
                  SUM(is_correct) AS correct_count
           FROM answers WHERE session_id = ?''',
        (session_id,)
    ).fetchone()

    total_answered = result['total_answered']
    correct_count = result['correct_count'] if result['correct_count'] else 0

    percentage = round((correct_count / total_answered) * 100) if total_answered > 0 else 0

    # Update the session record
    db.execute(
        '''UPDATE sessions SET score = ?, completed = 1,
           end_time = CURRENT_TIMESTAMP WHERE session_id = ?''',
        (correct_count, session_id)
    )
    db.commit()

    db.close()
    return jsonify({
        'score': correct_count,
        'total': total_answered,
        'percentage': percentage,
        'session_id': session_id
    })


if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)
