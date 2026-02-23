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
import random
from youtube_transcript_api import YouTubeTranscriptApi
from database import init_db, get_db


app = Flask(__name__)

# Flag to track if database has been initialised this run
_db_initialised = False


@app.before_request
def ensure_db():
    """
    Make sure the database is initialised before handling any request.
    This runs once per app lifetime, before the first request.
    Handles both `python app.py` and `flask run` startup methods.
    """
    global _db_initialised
    if not _db_initialised:
        init_db()
        _db_initialised = True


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
            # Close connection BEFORE redirect (response hasn't been sent yet)
            conn.close()

            # Redirect to question creation page for this video
            return redirect(url_for('create', video_id=video_id))

        except sqlite3.IntegrityError:
            # Video already exists -- just redirect to its question creation page
            cursor.execute('SELECT video_id FROM videos WHERE youtube_id = ?', (youtube_id,))
            video_id = cursor.fetchone()['video_id']
            # Close connection BEFORE redirect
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
    """
    Question creation page for the given video.
    GET: show the video with embedded player and question form
    POST: validate and save a new question to the database
    """
    conn = get_db()
    cursor = conn.cursor()

    # Grab the video info so we can show the title and embed the player
    cursor.execute('SELECT * FROM videos WHERE video_id = ?', (video_id,))
    video = cursor.fetchone()

    if not video:
        conn.close()
        return 'Video not found', 404

    if request.method == 'POST':
        # Student submitted a question -- time to validate and save
        timestamp_seconds = request.form.get('timestamp_seconds', '').strip()
        question_type = request.form.get('question_type', 'short_answer').strip()
        question_text = request.form.get('question_text', '').strip()
        correct_answer = request.form.get('correct_answer', '').strip()
        feedback_text = request.form.get('feedback_text', '').strip()
        hint_text = request.form.get('hint_text', '').strip()
        worked_example = request.form.get('worked_example', '').strip()
        options = request.form.get('options', '').strip()  # only used for MCQs

        # Server-side validation -- can't trust the client
        errors = []

        # Timestamp must be a non-negative integer
        if not timestamp_seconds:
            errors.append('Timestamp is required')
        else:
            try:
                timestamp_seconds = int(timestamp_seconds)
                if timestamp_seconds < 0:
                    errors.append('Timestamp cannot be negative')
            except ValueError:
                errors.append('Timestamp must be a whole number')

        # Question text is required and shouldn't be too long
        if not question_text:
            errors.append('Question text is required')
        elif len(question_text) > 1000:
            errors.append('Question text is too long (max 1000 characters)')

        # Correct answer is required
        if not correct_answer:
            errors.append('Correct answer is required')
        elif len(correct_answer) > 500:
            errors.append('Correct answer is too long (max 500 characters)')

        # Feedback text is required -- this is what makes wrong answers constructive
        if not feedback_text:
            errors.append('Feedback text is required')
        elif len(feedback_text) > 1000:
            errors.append('Feedback text is too long (max 1000 characters)')

        # Hint text is required -- shown after the first wrong attempt to scaffold reasoning
        if not hint_text:
            errors.append('Hint text is required')
        elif len(hint_text) > 1000:
            errors.append('Hint text is too long (max 1000 characters)')

        # Worked example is required -- shown after the second wrong attempt with full solution
        if not worked_example:
            errors.append('Worked example is required')
        elif len(worked_example) > 2000:
            errors.append('Worked example is too long (max 2000 characters)')

        # Question type must be valid
        if question_type not in ['short_answer', 'mcq']:
            errors.append('Invalid question type')

        # If it's an MCQ, validate the options
        if question_type == 'mcq':
            if not options:
                errors.append('MCQ options are required (comma-separated)')
            else:
                # Split the options and check them
                option_list = [opt.strip() for opt in options.split(',')]
                option_list = [opt for opt in option_list if opt]  # remove empty strings

                if len(option_list) < 2:
                    errors.append('MCQ needs at least 2 options')
                elif correct_answer not in option_list:
                    errors.append('Correct answer must be one of the MCQ options')
        else:
            # Short answer questions don't use the options field
            options = None

        # If we found any problems, re-render the form with the errors
        # Don't re-run transcript analysis on error re-renders -- pass empty suggestions list
        if errors:
            questions = get_questions_for_video(video_id)
            conn.close()
            return render_template('create.html', video=video, questions=questions, errors=errors, form_data=request.form, suggestions=[])

        # All validation passed -- save to the database
        # The ? stops SQL injection (this was drilled into us in class)
        cursor.execute('''
            INSERT INTO questions (video_id, timestamp_seconds, question_text,
                                  correct_answer, feedback_text, hint_text,
                                  worked_example, question_type, options)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (video_id, timestamp_seconds, question_text, correct_answer, feedback_text, hint_text, worked_example, question_type, options))
        conn.commit()
        conn.close()

        # Redirect back to the same page so they see the updated questions list
        return redirect(url_for('create', video_id=video_id))

    # GET request -- just show the page with the list of existing questions
    questions = get_questions_for_video(video_id)
    # get_questions_for_video opens and closes its own connection, so close this one now
    conn.close()

    # Sprint 4: Try to fetch transcript and generate checkpoint suggestions
    # If it fails (no captions, API error, etc.), just fall back to manual mode
    suggestions = []
    raw_transcript = get_video_transcript(video['youtube_id'])
    if raw_transcript:
        # Run the full transcript analysis pipeline from Design 2.3
        segments = normalize_transcript(raw_transcript)
        windows = calculate_density_windows(segments, window_size=5)
        boundaries = detect_topic_boundaries(segments, windows, shift_threshold=0.3)
        suggestions = rank_checkpoint_suggestions(windows, boundaries, segments, min_spacing=60, max_suggestions=8)
        print(f"Generated {len(suggestions)} checkpoint suggestions")

    return render_template('create.html', video=video, questions=questions, errors=None, form_data=None, suggestions=suggestions)


def get_questions_for_video(video_id):
    """
    Get all questions for a video, ordered by when they appear in the video.
    Returns a list of question rows.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Query from Design 2.2 -- gets questions in timestamp order
    cursor.execute('''
        SELECT question_id, timestamp_seconds, question_text, question_type
        FROM questions
        WHERE video_id = ?
        ORDER BY timestamp_seconds ASC
    ''', (video_id,))

    questions = cursor.fetchall()
    conn.close()
    return questions


@app.route('/watch/<int:video_id>')
def watch(video_id):
    """
    Video player page with checkpoint system.
    GET: create a new session, fetch video details, render the player page
    The checkpoint data is loaded via AJAX from /api/checkpoints/ once the page loads
    """
    conn = get_db()
    cursor = conn.cursor()

    # Grab the video info
    cursor.execute('SELECT * FROM videos WHERE video_id = ?', (video_id,))
    video = cursor.fetchone()

    if not video:
        conn.close()
        return 'Video not found', 404

    # Count how many questions this video has
    # If there are no questions, redirect to the create page
    cursor.execute('SELECT COUNT(*) as count FROM questions WHERE video_id = ?', (video_id,))
    question_count = cursor.fetchone()['count']

    if question_count == 0:
        conn.close()
        # Can't watch a video with no questions -- send them to create page
        # (in a real system this would use flash messages, but keeping it simple)
        return redirect(url_for('create', video_id=video_id))

    # Create a new session for this viewing attempt
    # The ? stops SQL injection (Mr. Chen was very particular about this)
    cursor.execute('''
        INSERT INTO sessions (video_id, total_questions, completed)
        VALUES (?, ?, 0)
    ''', (video_id, question_count))
    conn.commit()

    # Get the session_id that was just created
    session_id = cursor.lastrowid
    conn.close()

    # Sprint 4: Fetch transcript for preparation window and transcript hints
    # If not available, just pass None -- the JS will handle the fallback
    raw_transcript = get_video_transcript(video['youtube_id'])
    transcript_segments = None
    if raw_transcript:
        transcript_segments = normalize_transcript(raw_transcript)
        # Convert to JSON-serializable format (set -> list)
        for segment in transcript_segments:
            segment['unique_words'] = list(segment['unique_words'])

    # Pass the video, session_id, question count, and transcript to the template
    return render_template('watch.html', video=video, session_id=session_id, total_questions=question_count, transcript_segments=transcript_segments)


@app.route('/api/checkpoints/<int:video_id>')
def api_checkpoints(video_id):
    """
    API endpoint that returns all checkpoint data for a video as JSON.
    This gets called by JavaScript on page load -- the checkpoint algorithm
    needs all the question data in memory so it can check timestamps without
    waiting for the server every time.

    Anti-gaming measures:
    - MCQ options are shuffled using Fisher-Yates to prevent students memorising positions
    - correct_answer is NOT included in the response (prevents console inspection cheating)
    """
    conn = get_db()
    cursor = conn.cursor()

    # Query from Design 2.2 -- gets all questions in timestamp order
    # The ORDER BY is critical because the checkpoint algorithm relies on
    # questions being in the right sequence
    # Now includes hint_text and worked_example for multi-stage feedback support
    cursor.execute('''
        SELECT question_id, timestamp_seconds, question_text,
               correct_answer, feedback_text, hint_text, worked_example,
               question_type, options
        FROM questions
        WHERE video_id = ?
        ORDER BY timestamp_seconds ASC
    ''', (video_id,))

    checkpoints = cursor.fetchall()
    conn.close()

    # Convert Row objects to dictionaries so jsonify can handle them
    # Row objects from sqlite3 support dict() conversion
    checkpoints_list = [dict(row) for row in checkpoints]

    # Apply anti-gaming measures to each checkpoint
    for checkpoint in checkpoints_list:
        # Remove correct_answer from the response -- students shouldn't be able to find it
        # in the browser console. The correct answer is only sent back AFTER they submit
        # their answer in the /api/submit-answer endpoint
        del checkpoint['correct_answer']

        # Shuffle MCQ options using Fisher-Yates algorithm to prevent position memorisation
        # I implemented Fisher-Yates manually instead of using random.shuffle() because
        # the NEA specification requires demonstrating algorithm knowledge
        if checkpoint['question_type'] == 'mcq' and checkpoint['options']:
            options = [o.strip() for o in checkpoint['options'].split(',')]

            # Fisher-Yates shuffle -- randomise option order on every page load
            # The algorithm works backwards through the list, swapping each element
            # with a random element from the remaining unshuffled portion
            # This is a guaranteed-uniform shuffle -- every permutation is equally likely
            for i in range(len(options) - 1, 0, -1):
                # Pick a random index from 0 to i (inclusive)
                j = random.randint(0, i)
                # Swap options[i] with options[j]
                options[i], options[j] = options[j], options[i]

            # Put the shuffled options back as a comma-separated string
            checkpoint['options'] = ','.join(options)

    return jsonify(checkpoints_list)


@app.route('/api/submit-answer', methods=['POST'])
def api_submit_answer():
    """
    API endpoint for answer submission and evaluation.
    Receives JSON: {session_id, question_id, student_answer, attempt_number, checkpoint_timestamp (optional)}
    Returns JSON: {is_correct, feedback, hint (attempt 1), transcript_hint (attempt 1, optional),
                   worked_example (attempt 2), correct_answer (attempt 2), can_retry, can_continue}

    Multi-stage feedback support:
    - First wrong answer: show feedback + hint + transcript hint (if available), allow retry
    - Second wrong answer: show feedback + worked example + correct answer, no retry
    - Correct answer: congratulate and continue

    Sprint 4: Transcript-inferred hints
    On first wrong answer, if checkpoint_timestamp is provided and transcript is available,
    fetch the transcript context around that timestamp as an additional hint.
    This helps students re-read what the video said at that point.

    Only the FIRST attempt gets saved to the database -- retries are for learning,
    not scoring. The original answer is what counts for the session score.
    """
    # Get the JSON payload from the request
    data = request.get_json()
    session_id = data.get('session_id')
    question_id = data.get('question_id')
    student_answer = data.get('student_answer', '').strip()
    attempt_number = data.get('attempt_number', 1)  # defaults to 1 for backwards compatibility
    checkpoint_timestamp = data.get('checkpoint_timestamp')  # optional, for transcript hint

    # Basic validation -- make sure we have all required fields
    if not session_id or not question_id or not student_answer:
        return jsonify({'error': 'Missing required fields'}), 400

    conn = get_db()
    cursor = conn.cursor()

    # Fetch the question data AND the video's youtube_id (for transcript fetching)
    # JOIN with videos table so we can get the youtube_id in one query
    cursor.execute('''
        SELECT q.correct_answer, q.feedback_text, q.hint_text, q.worked_example, q.question_type,
               v.youtube_id
        FROM questions q
        JOIN videos v ON q.video_id = v.video_id
        WHERE q.question_id = ?
    ''', (question_id,))

    question = cursor.fetchone()

    if not question:
        conn.close()
        return jsonify({'error': 'Question not found'}), 404

    correct_answer = question['correct_answer']
    feedback_text = question['feedback_text']
    hint_text = question['hint_text']
    worked_example = question['worked_example']
    question_type = question['question_type']
    youtube_id = question['youtube_id']  # needed for transcript fetch

    # Evaluate the answer using the algorithm from Design 2.3
    if question_type == 'mcq':
        # MCQ is straightforward -- exact match on the selected option
        is_correct = (student_answer == correct_answer)
    else:
        # Short answer -- normalise both strings before comparing
        # This handles case differences, trailing spaces, and punctuation
        cleaned_student = normalise_answer(student_answer)
        cleaned_correct = normalise_answer(correct_answer)
        is_correct = (cleaned_student == cleaned_correct)

    # Convert boolean to 0/1 for SQLite
    is_correct_int = 1 if is_correct else 0

    # Only save to the database on the FIRST attempt
    # Retries are for learning, not scoring -- the original answer is what counts
    # This ensures the session score reflects the student's initial understanding
    if attempt_number == 1:
        cursor.execute('''
            INSERT INTO answers (session_id, question_id, student_answer, is_correct)
            VALUES (?, ?, ?, ?)
        ''', (session_id, question_id, student_answer, is_correct_int))
        conn.commit()

    conn.close()

    # Build the response based on correctness and attempt number
    response = {
        'is_correct': is_correct,
        'student_answer': student_answer,
        'attempt_number': attempt_number
    }

    if is_correct:
        # Correct answer -- provide positive feedback
        if attempt_number == 1:
            response['feedback'] = 'Correct!'
        else:
            # Got it right after using the hint -- still correct, but acknowledge they needed help
            response['feedback'] = 'Correct after hint!'
        response['can_continue'] = True
    else:
        # Wrong answer -- multi-stage feedback based on attempt number
        if attempt_number == 1:
            # First wrong attempt: show feedback + hint, scaffold their reasoning
            response['feedback'] = feedback_text
            response['hint'] = hint_text
            response['can_retry'] = True
            response['can_continue'] = False

            # Sprint 4: Try to add transcript hint if checkpoint_timestamp is provided
            # This is an optional enhancement -- if it fails, we just skip it gracefully
            if checkpoint_timestamp is not None:
                try:
                    # Fetch the raw transcript for this video
                    raw_transcript = get_video_transcript(youtube_id)

                    if raw_transcript:
                        # Normalize it to get the cleaned segments with metadata
                        normalized_segments = normalize_transcript(raw_transcript)

                        # Extract the transcript hint (±15 seconds around the checkpoint)
                        transcript_hint = get_transcript_hint(normalized_segments, checkpoint_timestamp)

                        # If we got a hint, include it in the response
                        if transcript_hint:
                            response['transcript_hint'] = transcript_hint
                except Exception as e:
                    # Transcript fetching can fail for many reasons (no captions, API error, etc.)
                    # Don't let that crash the whole answer submission -- just log and continue
                    print(f"Failed to fetch transcript hint: {e}")
                    # response doesn't get a transcript_hint field, frontend will handle gracefully

        else:
            # Second wrong attempt: show worked example + correct answer, no more retries
            # At this point they need to see the full solution to move forward
            response['feedback'] = feedback_text
            response['worked_example'] = worked_example
            response['correct_answer'] = correct_answer
            response['can_retry'] = False
            response['can_continue'] = True

    return jsonify(response)


def normalise_answer(text):
    """
    Normalise an answer string for comparison.
    From Design 2.3 -- this is the string cleanup algorithm.

    Steps:
    1. Convert to lowercase
    2. Strip leading/trailing whitespace
    3. Strip trailing punctuation (.!?,)

    This catches common variations like "Photosynthesis" vs "photosynthesis."
    or "supply and demand  " vs "supply and demand"
    """
    # Step 1: lowercase everything
    text = text.lower()

    # Step 2: strip leading/trailing whitespace
    text = text.strip()

    # Step 3: strip trailing punctuation
    # The pseudocode uses a while loop -- I'll do the same
    punctuation = '.!?,'
    while len(text) > 0 and text[-1] in punctuation:
        text = text[:-1]  # remove the last character

    return text


# --- TRANSCRIPT INTELLIGENCE FUNCTIONS (Sprint 4 Stage 1) ---

def get_video_transcript(youtube_id):
    """
    Fetch the transcript for a YouTube video using the youtube-transcript-api.
    Returns a list of transcript segments, or None if the transcript isn't available.
    Each segment has: text, start (seconds), duration.

    This can fail for videos without captions, age-restricted videos, or API errors.
    When it fails, we just fall back to manual checkpoint creation.
    """
    try:
        # Create an API instance and fetch the transcript
        # The API returns a FetchedTranscript object which is iterable
        api = YouTubeTranscriptApi()
        fetched = api.fetch(youtube_id)

        # Convert to list of dictionaries for easier processing
        # Each segment is a FetchedTranscriptSnippet with text, start, duration attributes
        transcript = []
        for segment in fetched:
            transcript.append({
                'text': segment.text,
                'start': segment.start,
                'duration': segment.duration
            })

        print(f"Transcript fetched: {len(transcript)} segments")
        return transcript
    except Exception as e:
        # Could fail for many reasons: no captions, age-restricted, API change, no internet
        # We don't show errors to the user -- just silently fall back to manual mode
        print(f"Transcript fetch failed: {e}")
        return None


def normalize_transcript(raw_transcript):
    """
    Clean up the raw transcript segments and add metadata for the analysis algorithms.
    From Design 2.3 -- this adds word_count and unique_words to each segment.

    The unique_words set is what we'll use for the density calculations next.
    Converting to lowercase here means "Supply" and "supply" count as the same word.
    """
    segments = []
    for segment in raw_transcript:
        # Split the text into words and strip punctuation from each one
        # Without this, "photosynthesis!" and "photosynthesis" are treated as different words
        # which messes up density calculations and produces ugly keywords like '"ew!' or 'living.'
        # Use regex to extract only alphabetic words (strips all punctuation cleanly)
        # This handles edge cases like "no...no...yes", "don't", "it's", "(ATP)"
        raw_text = segment['text'].lower().strip()
        words = re.findall(r'[a-z]+', raw_text)

        cleaned = {
            'text': segment['text'].lower().strip(),
            'start_seconds': int(segment['start']),  # convert float to int
            'duration': segment['duration'],
            'word_count': len(words),
            'unique_words': set(words)  # set automatically removes duplicates
        }
        segments.append(cleaned)

    return segments


def calculate_density_windows(segments, window_size=5):
    """
    Slide a window across the transcript and calculate vocabulary density for each position.
    From Design 2.3 -- density = unique words / total words in the window.

    Higher density means more diverse vocabulary, which usually signals content-rich material
    rather than filler phrases like "so what I'm saying is..."

    Window size of 5 segments is a starting guess -- each segment is 2-4 seconds of speech,
    so 5 segments covers roughly 10-20 seconds, which feels like a "concept chunk."
    """
    windows = []

    # Slide the window across the segments
    # We stop when there aren't enough segments left to fill a full window
    for i in range(len(segments) - window_size + 1):
        total_words = 0
        unique_words = set()

        # Gather all words across this window's segments
        for j in range(i, i + window_size):
            total_words += segments[j]['word_count']
            unique_words = unique_words.union(segments[j]['unique_words'])

        # Calculate density: unique words / total words
        # Higher ratio = more diverse vocabulary = likely more content
        if total_words > 0:
            density = len(unique_words) / total_words
        else:
            density = 0

        window = {
            'start_idx': i,
            'end_idx': i + window_size,
            'timestamp': segments[i]['start_seconds'],
            'density': density
        }
        windows.append(window)

    return windows


def detect_topic_boundaries(segments, windows, shift_threshold=0.3):
    """
    Compare vocabulary in consecutive windows to find topic shifts.
    From Design 2.3 -- if 30% or more of the words are completely new, that's a boundary.

    The idea is: when the speaker switches topics, they start using different words.
    "Supply and demand" vs "photosynthesis and chlorophyll" -- totally different vocabularies.

    We use set difference here -- currWords.difference(prevWords) gives only the NEW words.
    This is the same set theory from our data structures unit.
    """
    boundaries = []

    # Compare each window with the previous one
    for i in range(1, len(windows)):
        prev_window = windows[i - 1]
        curr_window = windows[i]

        # Collect unique words for each window
        prev_words = set()
        curr_words = set()

        for j in range(prev_window['start_idx'], prev_window['end_idx']):
            prev_words = prev_words.union(segments[j]['unique_words'])

        for j in range(curr_window['start_idx'], curr_window['end_idx']):
            curr_words = curr_words.union(segments[j]['unique_words'])

        # How many words in the current window are NEW (not in previous window)?
        new_words = curr_words.difference(prev_words)
        if len(curr_words) > 0:
            shift_score = len(new_words) / len(curr_words)
        else:
            shift_score = 0

        # If more than 30% of the vocabulary is new, mark this as a topic boundary
        if shift_score >= shift_threshold:
            boundary = {
                'timestamp': curr_window['timestamp'],
                'shift_score': shift_score
            }
            boundaries.append(boundary)

    return boundaries


def extract_keywords(words, top_n=3):
    """
    Extract the most common keywords from a list of words.
    From Design 2.3 -- simple frequency counting with stopword filtering.

    Stopwords are common English words like "the", "a", "is" that don't tell you
    what the content is about. We filter those out and count what's left.

    This is used for the preparation window -- showing students what's coming up.
    """
    # Common English stopwords -- words that don't carry much meaning
    # Expanded list because YouTube transcripts have lots of filler ("going to", "let's look at")
    stopwords = {
        'the', 'a', 'an', 'is', 'it', 'in', 'on', 'at', 'to',
        'and', 'or', 'of', 'for', 'so', 'but', 'this', 'that',
        'with', 'you', 'we', 'they', 'are', 'was', 'be', 'have',
        'do', 'its', 'can', 'will', 'just', 'not', 'what', 'how',
        'going', 'about', 'would', 'could', 'should', 'like', 'know',
        'really', 'thing', 'things', 'actually', 'right', 'look',
        'lets', "let's", 'okay', 'also', 'well', 'now', 'here',
        'there', 'then', 'than', 'very', 'been', 'being', 'were',
        'from', 'into', 'some', 'more', 'other', 'which', 'when',
        'where', 'them', 'these', 'those', 'does', 'did', 'had',
        'has', 'get', 'got', 'say', 'said', 'need', 'way', 'want',
        'see', 'come', 'make', 'take', 'give', 'our', 'your', 'out',
        'all', 'one', 'two', 'new', 'first', 'even', 'back', 'only',
        'keep', 'watch', 'video', 'talking', 'called', 'another',
        'kind', 'much', 'many', 'each', 'every', 'most', 'such',
        'through', 'before', 'after', 'over', 'between', 'under',
        'again', 'further', 'once', 'here', 'both', 'down', 'same',
        'little', 'whole', 'still', 'might', 'must', 'part', 'group',
        'ride', 'dead', 'gross', 'entire', 'goes', 'maybe', 'below',
        'above', 'played', 'loved', 'hated', 'watching', 'backwards',
        'forward', 'basically', 'literally', 'pretty', 'stuff',
        'yeah', 'gonna', 'wanna', 'gotta', 'kinda', 'sorta',
        'sure', 'means', 'mean', 'time', 'help', 'turn', 'point',
        'left', 'real', 'used', 'good', 'best', 'long', 'high',
        'next', 'last', 'just', 'work', 'different', 'important',
        'think', 'start', 'place', 'great', 'hand', 'number',
        'either', 'onto', 'ever', 'eaten', 'needs', 'talk', 'talked',
        'able', 'away', 'done', 'enough', 'found', 'head', 'life',
        'live', 'open', 'show', 'side', 'small', 'large', 'told',
        'upon', 'while', 'along', 'began', 'close', 'learn', 'line'
    }

    frequency = {}
    for word in words:
        # Skip stopwords and short words (3 chars or less are almost always filler)
        if word not in stopwords and len(word) > 3:
            if word in frequency:
                frequency[word] += 1
            else:
                frequency[word] = 1

    # Sort by frequency descending, take top N
    sorted_words = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    keywords = [word for word, count in sorted_words[:top_n]]

    return keywords


def rank_checkpoint_suggestions(windows, boundaries, segments, min_spacing=60, max_suggestions=8):
    """
    Combine density scores and topic boundaries to rank checkpoint candidates.
    From Design 2.3 -- weighted scoring with greedy spacing selection.

    The greedy part means: pick the highest-scored candidate, then skip anything
    within 60 seconds of it, then pick the next best, and so on. This prevents
    all the suggestions clustering in one dense section of the video.

    The minimum spacing of 60 seconds means roughly one suggestion per minute,
    which feels about right for typical educational videos.
    """
    candidates = []

    # Score each window position
    # Skip windows in the first 15 seconds -- that's always intro/greeting, never a good checkpoint
    for window in windows:
        if window['timestamp'] < 15:
            continue

        score = window['density']

        # Bonus points if this window is near a topic boundary
        # Being near a boundary means the content is shifting here
        for boundary in boundaries:
            if abs(window['timestamp'] - boundary['timestamp']) <= 10:
                score = score + boundary['shift_score'] * 0.5

        # Extract keywords from this window for display in the UI
        window_words = []
        for j in range(window['start_idx'], window['end_idx']):
            window_words.extend(list(segments[j]['unique_words']))
        keywords = extract_keywords(window_words, top_n=3)

        candidate = {
            'timestamp': window['timestamp'],
            'confidence': score,
            'keywords': keywords
        }
        candidates.append(candidate)

    # Sort by confidence, highest first
    candidates.sort(key=lambda x: x['confidence'], reverse=True)

    # Greedy selection: pick the best, skip anything too close to it
    suggestions = []
    for candidate in candidates:
        too_close = False
        for selected in suggestions:
            if abs(candidate['timestamp'] - selected['timestamp']) < min_spacing:
                too_close = True
                break

        if not too_close:
            suggestions.append(candidate)

        # Stop when we have enough suggestions
        if len(suggestions) >= max_suggestions:
            break

    # Re-sort chronologically for display (makes more sense in the UI)
    suggestions.sort(key=lambda x: x['timestamp'])

    # Normalize confidence scores to 0-100 range so the UI bars show relative differences
    # Without this, raw density scores cluster around 0.7-0.95 and all bars look the same
    if len(suggestions) > 1:
        scores = [s['confidence'] for s in suggestions]
        min_score = min(scores)
        max_score = max(scores)
        score_range = max_score - min_score

        if score_range > 0:
            for s in suggestions:
                # Scale to 30-100 range (minimum 30% so even the weakest suggestion has a visible bar)
                s['confidence'] = 30 + ((s['confidence'] - min_score) / score_range) * 70
        else:
            # All scores are identical -- just set them all to 65%
            for s in suggestions:
                s['confidence'] = 65
    elif len(suggestions) == 1:
        suggestions[0]['confidence'] = 80

    return suggestions


def get_transcript_hint(transcript_segments, checkpoint_timestamp, context_window=15):
    """
    Extract the transcript text around a checkpoint timestamp for hint fallback.
    From Design 2.3 -- this pulls ±15 seconds of what the video said.

    This is used as an optional hint -- "Here's what the video said around this point."
    Sometimes re-reading the speaker's exact words helps it click.

    If the transcript isn't available, this returns None and we skip this hint step.
    """
    relevant_text = []

    for segment in transcript_segments:
        if abs(segment['start_seconds'] - checkpoint_timestamp) <= context_window:
            relevant_text.append(segment['text'])

    if len(relevant_text) == 0:
        return None

    # Join segments into a readable paragraph
    hint = ' '.join(relevant_text)
    return hint


@app.route('/api/complete-session', methods=['POST'])
def api_complete_session():
    """
    API endpoint for session completion.
    Receives JSON: {session_id}
    Calculates the score by counting correct answers, updates the session record,
    and returns JSON: {score, total, percentage, session_id}

    This gets called by JavaScript when the student answers the last checkpoint.
    """
    data = request.get_json()
    session_id = data.get('session_id')

    if not session_id:
        return jsonify({'error': 'Missing session_id'}), 400

    conn = get_db()
    cursor = conn.cursor()

    # Calculate the score using the query from Design 2.2
    # SUM(is_correct) is a trick -- since is_correct is 0 or 1, summing gives you the count
    cursor.execute('''
        SELECT COUNT(*) AS total_answered, SUM(is_correct) AS correct_count
        FROM answers WHERE session_id = ?
    ''', (session_id,))

    result = cursor.fetchone()
    total_answered = result['total_answered']
    correct_count = result['correct_count'] or 0  # handle NULL if no correct answers

    # Calculate percentage (integer is fine for this project)
    if total_answered > 0:
        percentage = round((correct_count / total_answered) * 100)
    else:
        # This shouldn't happen, but better safe than sorry
        percentage = 0

    # Update the session record to mark it complete
    # The ? stops SQL injection (this was drilled into us in class)
    cursor.execute('''
        UPDATE sessions SET score = ?, completed = 1, end_time = CURRENT_TIMESTAMP
        WHERE session_id = ?
    ''', (correct_count, session_id))
    conn.commit()
    conn.close()

    # Send back the score data so JavaScript can redirect to the summary page
    return jsonify({
        'score': correct_count,
        'total': total_answered,
        'percentage': percentage,
        'session_id': session_id
    })


@app.route('/summary/<int:session_id>')
def summary(session_id):
    """
    Session summary page after completing all checkpoints.
    GET: fetch session details and per-question breakdown, render the summary page
    Shows the score, percentage, and every question with the student's answer
    """
    conn = get_db()
    cursor = conn.cursor()

    # Get the session info joined with video details
    # Need the video title and video_id for the "Watch Again" link
    cursor.execute('''
        SELECT s.session_id, s.score, s.total_questions, s.start_time, s.completed,
               v.title, v.video_id, v.youtube_id
        FROM sessions s
        JOIN videos v ON s.video_id = v.video_id
        WHERE s.session_id = ?
    ''', (session_id,))

    session = cursor.fetchone()

    if not session:
        conn.close()
        return 'Session not found', 404

    # Don't allow viewing summary for incomplete sessions (score will be NULL)
    if not session['completed']:
        conn.close()
        return 'This session is not complete yet', 400

    # Calculate percentage for display
    percentage = round((session['score'] / session['total_questions']) * 100)

    # Get the per-question breakdown using the JOIN query from Design 2.2
    # Ordered by timestamp so the questions appear in the same order as the video
    cursor.execute('''
        SELECT q.question_text, q.correct_answer, q.feedback_text, q.timestamp_seconds,
               a.student_answer, a.is_correct
        FROM answers a
        JOIN questions q ON a.question_id = q.question_id
        WHERE a.session_id = ?
        ORDER BY q.timestamp_seconds ASC
    ''', (session_id,))

    answers = cursor.fetchall()
    conn.close()

    # Pass everything to the template
    return render_template('summary.html', session=session, answers=answers, percentage=percentage)


@app.route('/edit-question/<int:question_id>', methods=['GET', 'POST'])
def edit_question(question_id):
    """
    Edit an existing question.
    GET: fetch the question and pre-populate the form
    POST: validate and update the question in the database
    """
    conn = get_db()
    cursor = conn.cursor()

    # Grab the question data first
    cursor.execute('SELECT * FROM questions WHERE question_id = ?', (question_id,))
    question = cursor.fetchone()

    if not question:
        conn.close()
        return 'Question not found', 404

    # Need the video info for the page header and redirect
    video_id = question['video_id']
    cursor.execute('SELECT * FROM videos WHERE video_id = ?', (video_id,))
    video = cursor.fetchone()

    if request.method == 'POST':
        # Same validation as the create route -- can't let invalid data through
        timestamp_seconds = request.form.get('timestamp_seconds', '').strip()
        question_type = request.form.get('question_type', 'short_answer').strip()
        question_text = request.form.get('question_text', '').strip()
        correct_answer = request.form.get('correct_answer', '').strip()
        feedback_text = request.form.get('feedback_text', '').strip()
        hint_text = request.form.get('hint_text', '').strip()
        worked_example = request.form.get('worked_example', '').strip()
        options = request.form.get('options', '').strip()

        errors = []

        # Validate timestamp
        if not timestamp_seconds:
            errors.append('Timestamp is required')
        else:
            try:
                timestamp_seconds = int(timestamp_seconds)
                if timestamp_seconds < 0:
                    errors.append('Timestamp cannot be negative')
            except ValueError:
                errors.append('Timestamp must be a whole number')

        # Validate question text
        if not question_text:
            errors.append('Question text is required')
        elif len(question_text) > 1000:
            errors.append('Question text is too long (max 1000 characters)')

        # Validate correct answer
        if not correct_answer:
            errors.append('Correct answer is required')
        elif len(correct_answer) > 500:
            errors.append('Correct answer is too long (max 500 characters)')

        # Validate feedback text
        if not feedback_text:
            errors.append('Feedback text is required')
        elif len(feedback_text) > 1000:
            errors.append('Feedback text is too long (max 1000 characters)')

        # Validate hint text
        if not hint_text:
            errors.append('Hint text is required')
        elif len(hint_text) > 1000:
            errors.append('Hint text is too long (max 1000 characters)')

        # Validate worked example
        if not worked_example:
            errors.append('Worked example is required')
        elif len(worked_example) > 2000:
            errors.append('Worked example is too long (max 2000 characters)')

        # Validate question type
        if question_type not in ['short_answer', 'mcq']:
            errors.append('Invalid question type')

        # Validate MCQ options
        if question_type == 'mcq':
            if not options:
                errors.append('MCQ options are required (comma-separated)')
            else:
                option_list = [opt.strip() for opt in options.split(',')]
                option_list = [opt for opt in option_list if opt]

                if len(option_list) < 2:
                    errors.append('MCQ needs at least 2 options')
                elif correct_answer not in option_list:
                    errors.append('Correct answer must be one of the MCQ options')
        else:
            options = None

        # If validation failed, re-render with errors
        if errors:
            conn.close()
            return render_template('edit_question.html', video=video, question=question, errors=errors, form_data=request.form)

        # All good -- update the question in the database
        cursor.execute('''
            UPDATE questions
            SET timestamp_seconds = ?, question_text = ?, correct_answer = ?,
                feedback_text = ?, hint_text = ?, worked_example = ?,
                question_type = ?, options = ?
            WHERE question_id = ?
        ''', (timestamp_seconds, question_text, correct_answer, feedback_text,
              hint_text, worked_example, question_type, options, question_id))
        conn.commit()
        conn.close()

        # Send them back to the create page to see the updated list
        return redirect(url_for('create', video_id=video_id))

    # GET request -- show the edit form with pre-filled values
    conn.close()
    return render_template('edit_question.html', video=video, question=question, errors=None, form_data=None)


@app.route('/delete-question/<int:question_id>', methods=['POST'])
def delete_question(question_id):
    """
    Delete a question and any answers referencing it.
    POST only -- no GET endpoint since deletion should always be intentional.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Need the video_id for the redirect before we delete the question
    cursor.execute('SELECT video_id FROM questions WHERE question_id = ?', (question_id,))
    question = cursor.fetchone()

    if not question:
        conn.close()
        return 'Question not found', 404

    video_id = question['video_id']

    # Delete any answers first (foreign key constraint would block otherwise)
    # Even though CASCADE should handle this, being explicit is safer
    cursor.execute('DELETE FROM answers WHERE question_id = ?', (question_id,))

    # Now delete the question itself
    cursor.execute('DELETE FROM questions WHERE question_id = ?', (question_id,))
    conn.commit()
    conn.close()

    # Back to the create page
    return redirect(url_for('create', video_id=video_id))


@app.route('/delete-video/<int:video_id>', methods=['POST'])
def delete_video(video_id):
    """
    Delete a video and CASCADE to all related data (questions, sessions, answers).
    POST only -- deletion should always be intentional and confirmed.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Verify the video exists
    cursor.execute('SELECT * FROM videos WHERE video_id = ?', (video_id,))
    video = cursor.fetchone()

    if not video:
        conn.close()
        return 'Video not found', 404

    # Delete cascade path: video → questions → answers, video → sessions → answers
    # Need to manually delete everything because SQLite CASCADE isn't always reliable
    # Get all question IDs for this video
    cursor.execute('SELECT question_id FROM questions WHERE video_id = ?', (video_id,))
    question_ids = [row['question_id'] for row in cursor.fetchall()]

    # Delete all answers for these questions
    for qid in question_ids:
        cursor.execute('DELETE FROM answers WHERE question_id = ?', (qid,))

    # Get all session IDs for this video
    cursor.execute('SELECT session_id FROM sessions WHERE video_id = ?', (video_id,))
    session_ids = [row['session_id'] for row in cursor.fetchall()]

    # Delete all answers for these sessions
    for sid in session_ids:
        cursor.execute('DELETE FROM answers WHERE session_id = ?', (sid,))

    # Now delete sessions
    cursor.execute('DELETE FROM sessions WHERE video_id = ?', (video_id,))

    # Now delete questions
    cursor.execute('DELETE FROM questions WHERE video_id = ?', (video_id,))

    # Finally delete the video itself
    cursor.execute('DELETE FROM videos WHERE video_id = ?', (video_id,))

    conn.commit()
    conn.close()

    # Back to home page
    return redirect(url_for('home'))


@app.route('/progress')
def progress():
    """
    Progress tracking dashboard across all sessions.
    GET: fetch all completed sessions grouped by video, render the progress page
    Shows weakest videos first so students can see what needs work
    """
    # Build the progress data using the algorithm from Design 2.3
    progress_data = get_progress_data()

    # Pass to the template
    return render_template('progress.html', progress_data=progress_data)


def get_progress_data():
    """
    Get progress data for all videos with completed sessions.
    From Design 2.3 -- groups sessions by video, tracks best and latest scores,
    and sorts weakest-first so videos that need work appear at the top.

    Returns a sorted list of dictionaries, each containing:
    - title, video_id, youtube_id
    - attempts (count of completed sessions)
    - best_score, best_total, best_percentage
    - latest_score, latest_total, latest_percentage
    """
    conn = get_db()
    cursor = conn.cursor()

    # Query from Design 2.2 -- gets all completed sessions with video details
    # ORDER BY start_time DESC means the first session we see for each video is the latest
    cursor.execute('''
        SELECT s.score, s.total_questions, s.start_time,
               v.title, v.video_id, v.youtube_id
        FROM sessions s
        JOIN videos v ON s.video_id = v.video_id
        WHERE s.completed = 1
        ORDER BY s.start_time DESC
    ''')

    sessions = cursor.fetchall()
    conn.close()

    # Use a dictionary keyed by video_id to accumulate sessions
    video_progress = {}

    # Loop through each completed session
    for session in sessions:
        video_id = session['video_id']

        # If we haven't seen this video yet, create an entry for it
        if video_id not in video_progress:
            video_progress[video_id] = {
                'title': session['title'],
                'video_id': video_id,
                'youtube_id': session['youtube_id'],
                'attempts': 0,
                'best_score': 0,
                'best_total': 0,
                'best_percentage': 0,
                'latest_score': 0,
                'latest_total': 0,
                'latest_percentage': 0,
                'previous_percentage': 0
            }

        # Increment the attempts counter
        video_progress[video_id]['attempts'] += 1

        # Calculate percentage for this session
        percentage = round((session['score'] / session['total_questions']) * 100)

        # First one we see is the latest (because query is ordered by start_time DESC)
        # Second one we see is the previous (for trajectory display)
        if video_progress[video_id]['attempts'] == 2:
            video_progress[video_id]['previous_percentage'] = percentage

        if video_progress[video_id]['attempts'] == 1:
            video_progress[video_id]['latest_score'] = session['score']
            video_progress[video_id]['latest_total'] = session['total_questions']
            video_progress[video_id]['latest_percentage'] = percentage

        # Track the best score (highest percentage)
        if percentage > video_progress[video_id]['best_percentage']:
            video_progress[video_id]['best_score'] = session['score']
            video_progress[video_id]['best_total'] = session['total_questions']
            video_progress[video_id]['best_percentage'] = percentage

    # Convert dictionary to list and sort by best_percentage ascending (weakest first)
    # This is the key UX decision from Design 2.3 -- videos that need work show up at the top
    progress_list = sorted(video_progress.values(), key=lambda x: x['best_percentage'])

    return progress_list


# --- App runner ---

if __name__ == '__main__':
    # Initialize the database on startup (creates tables if they don't exist)
    init_db()

    # Run Flask in debug mode for development
    # Port 5002 because 5001 was in use
    app.run(debug=True, port=5002)
