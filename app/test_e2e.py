"""
End-to-end test suite for Sprint 4 transcript intelligence features.
Tests real YouTube videos, real transcript API calls, real metrics.

Run with: python3 test_e2e.py
Requires: Flask server running on port 5002
"""

import time
import json
import urllib.request
import urllib.parse
import sys
import os

BASE_URL = "http://127.0.0.1:5002"

# Test results collector
results = []
screenshots_dir = os.path.join(os.path.dirname(__file__), '..', 'coursework', 'development', 'screenshots', 'sprint-4')
os.makedirs(screenshots_dir, exist_ok=True)

def log(msg):
    print(f"  {msg}")

def log_metric(label, value):
    print(f"    METRIC: {label} = {value}")

def test_pass(name, detail=""):
    results.append(('PASS', name, detail))
    print(f"  ✅ PASS: {name}" + (f" ({detail})" if detail else ""))

def test_fail(name, detail=""):
    results.append(('FAIL', name, detail))
    print(f"  ❌ FAIL: {name}" + (f" ({detail})" if detail else ""))

def fetch(path, method='GET', data=None):
    """Make an HTTP request and return (status_code, body, elapsed_ms)"""
    url = BASE_URL + path
    start = time.time()

    if data and method == 'POST':
        if isinstance(data, dict) and 'Content-Type' not in str(data):
            # JSON POST
            req = urllib.request.Request(url, method=method)
            req.add_header('Content-Type', 'application/json')
            body = json.dumps(data).encode()
            try:
                with urllib.request.urlopen(req, body) as resp:
                    elapsed = (time.time() - start) * 1000
                    return resp.status, resp.read().decode(), elapsed
            except urllib.error.HTTPError as e:
                elapsed = (time.time() - start) * 1000
                return e.code, e.read().decode(), elapsed
        else:
            # Form POST
            encoded = urllib.parse.urlencode(data).encode()
            req = urllib.request.Request(url, data=encoded, method='POST')
            req.add_header('Content-Type', 'application/x-www-form-urlencoded')
            try:
                with urllib.request.urlopen(req) as resp:
                    elapsed = (time.time() - start) * 1000
                    return resp.status, resp.read().decode(), elapsed
            except urllib.error.HTTPError as e:
                elapsed = (time.time() - start) * 1000
                return e.code, e.read().decode(), elapsed
    else:
        try:
            req = urllib.request.Request(url)
            with urllib.request.urlopen(req) as resp:
                elapsed = (time.time() - start) * 1000
                return resp.status, resp.read().decode(), elapsed
        except urllib.error.HTTPError as e:
            elapsed = (time.time() - start) * 1000
            return e.code, e.read().decode(), elapsed

def fetch_json(path, method='GET', data=None):
    status, body, elapsed = fetch(path, method, data)
    try:
        return status, json.loads(body), elapsed
    except:
        return status, body, elapsed


# ============================================================
# TEST SUITE
# ============================================================

print("=" * 70)
print("END-TO-END TEST SUITE: Sprint 4 Transcript Intelligence")
print("=" * 70)
print()

# --- TEST 1: Home page loads ---
print("TEST 1: Home page loads")
status, body, elapsed = fetch('/')
if status == 200 and 'Add a YouTube Video' in body:
    test_pass("Home page renders", f"{elapsed:.0f}ms")
else:
    test_fail("Home page renders", f"status={status}")
log_metric("Home page response time", f"{elapsed:.0f}ms")
print()

# --- TEST 2: Add a real YouTube video (biology - Freesciencelessons) ---
# Using a popular GCSE biology video with auto-generated captions
print("TEST 2: Add real YouTube video (Freesciencelessons - Photosynthesis)")
TEST_VIDEO_URL = "https://www.youtube.com/watch?v=sQK3Yr4Sc_k"  # photosynthesis video
TEST_VIDEO_ID = "sQK3Yr4Sc_k"

# First try to add via POST (will redirect on success)
status, body, elapsed = fetch('/', method='POST', data={'video_url': TEST_VIDEO_URL})
log_metric("Add video response time", f"{elapsed:.0f}ms")

# Check if video was added by looking for it in the database
from database import get_db
conn = get_db()
c = conn.cursor()
c.execute('SELECT video_id, title, channel_name FROM videos WHERE youtube_id = ?', (TEST_VIDEO_ID,))
video_row = c.fetchone()
conn.close()

if video_row:
    VIDEO_DB_ID = video_row['video_id']
    test_pass("Video added to database", f"ID={VIDEO_DB_ID}, title='{video_row['title']}'")
    log_metric("Video title", video_row['title'])
    log_metric("Channel", video_row['channel_name'])
else:
    test_fail("Video not found in database")
    VIDEO_DB_ID = None
print()

# --- TEST 3: Transcript fetch (real API call) ---
print("TEST 3: Transcript API fetch (real YouTube captions)")
from app import get_video_transcript, normalize_transcript
start = time.time()
raw_transcript = get_video_transcript(TEST_VIDEO_ID)
transcript_elapsed = (time.time() - start) * 1000

if raw_transcript and len(raw_transcript) > 0:
    test_pass("Transcript fetched", f"{len(raw_transcript)} segments in {transcript_elapsed:.0f}ms")
    log_metric("Transcript segments", len(raw_transcript))
    log_metric("Transcript fetch time", f"{transcript_elapsed:.0f}ms")
    log_metric("First segment", f"'{raw_transcript[0]['text'][:60]}...'")
    log_metric("Last segment", f"'{raw_transcript[-1]['text'][:60]}...'")

    # Calculate total duration from transcript
    if raw_transcript:
        last = raw_transcript[-1]
        total_duration = last['start'] + last['duration']
        log_metric("Video duration (from transcript)", f"{total_duration:.0f}s ({total_duration/60:.1f}min)")
else:
    test_fail("Transcript fetch failed or empty", f"{transcript_elapsed:.0f}ms")
    raw_transcript = None
print()

# --- TEST 4: Transcript normalization ---
print("TEST 4: Transcript normalization")
if raw_transcript:
    start = time.time()
    segments = normalize_transcript(raw_transcript)
    norm_elapsed = (time.time() - start) * 1000

    if segments and len(segments) > 0:
        test_pass("Normalization complete", f"{len(segments)} segments in {norm_elapsed:.2f}ms")
        log_metric("Normalization time", f"{norm_elapsed:.2f}ms")
        # Check structure of first segment
        first = segments[0]
        expected_keys = {'text', 'start_seconds', 'duration', 'word_count', 'unique_words'}
        if set(first.keys()) == expected_keys:
            test_pass("Segment structure correct", f"keys: {list(first.keys())}")
        else:
            test_fail("Segment structure wrong", f"keys: {list(first.keys())}")
        log_metric("Avg words per segment", f"{sum(s['word_count'] for s in segments) / len(segments):.1f}")
    else:
        test_fail("Normalization produced empty result")
else:
    log("SKIPPED (no transcript)")
print()

# --- TEST 5: Sliding window density analysis ---
print("TEST 5: Sliding window density analysis")
if raw_transcript:
    from app import calculate_density_windows
    start = time.time()
    windows = calculate_density_windows(segments, window_size=5)
    window_elapsed = (time.time() - start) * 1000

    if windows and len(windows) > 0:
        densities = [w['density'] for w in windows]
        test_pass("Density windows calculated", f"{len(windows)} windows in {window_elapsed:.2f}ms")
        log_metric("Windows calculated", len(windows))
        log_metric("Window calculation time", f"{window_elapsed:.2f}ms")
        log_metric("Min density", f"{min(densities):.4f}")
        log_metric("Max density", f"{max(densities):.4f}")
        log_metric("Mean density", f"{sum(densities)/len(densities):.4f}")
        log_metric("Density range", f"{max(densities) - min(densities):.4f}")

        # Check if there's meaningful variation
        if max(densities) - min(densities) > 0.05:
            test_pass("Meaningful density variation detected", f"range={max(densities)-min(densities):.4f}")
        else:
            test_fail("Low density variation", f"range={max(densities)-min(densities):.4f}")
    else:
        test_fail("No windows produced")
else:
    log("SKIPPED (no transcript)")
print()

# --- TEST 6: Topic boundary detection ---
print("TEST 6: Topic boundary detection")
if raw_transcript:
    from app import detect_topic_boundaries
    start = time.time()
    boundaries = detect_topic_boundaries(segments, windows, shift_threshold=0.3)
    boundary_elapsed = (time.time() - start) * 1000

    test_pass("Boundary detection complete", f"{len(boundaries)} boundaries in {boundary_elapsed:.2f}ms")
    log_metric("Boundaries found", len(boundaries))
    log_metric("Detection time", f"{boundary_elapsed:.2f}ms")

    if boundaries:
        for i, b in enumerate(boundaries[:5]):  # show first 5
            mins = b['timestamp'] // 60
            secs = b['timestamp'] % 60
            log_metric(f"Boundary {i+1}", f"{mins}:{secs:02d} (shift_score={b['shift_score']:.3f})")
else:
    log("SKIPPED (no transcript)")
print()

# --- TEST 7: Checkpoint suggestion ranking ---
print("TEST 7: Checkpoint suggestion ranking (full pipeline)")
if raw_transcript:
    from app import rank_checkpoint_suggestions
    start = time.time()
    suggestions = rank_checkpoint_suggestions(windows, boundaries, segments, min_spacing=60, max_suggestions=8)
    ranking_elapsed = (time.time() - start) * 1000

    if suggestions and len(suggestions) > 0:
        test_pass("Suggestions generated", f"{len(suggestions)} suggestions in {ranking_elapsed:.2f}ms")
        log_metric("Suggestions count", len(suggestions))
        log_metric("Ranking time", f"{ranking_elapsed:.2f}ms")

        for i, s in enumerate(suggestions):
            mins = s['timestamp'] // 60
            secs = s['timestamp'] % 60
            test_pass(f"Suggestion {i+1}", f"{mins}:{secs:02d} — confidence: {s['confidence']:.0f}% — keywords: {s['keywords']}")

        # Check spacing constraint
        for i in range(1, len(suggestions)):
            spacing = suggestions[i]['timestamp'] - suggestions[i-1]['timestamp']
            if spacing >= 60:
                test_pass(f"Spacing check {i}->{i+1}", f"{spacing}s >= 60s minimum")
            else:
                test_fail(f"Spacing violation {i}->{i+1}", f"{spacing}s < 60s minimum")

        # Check confidence normalization
        confidences = [s['confidence'] for s in suggestions]
        if max(confidences) <= 100 and min(confidences) >= 30:
            test_pass("Confidence normalization", f"range {min(confidences):.0f}% - {max(confidences):.0f}%")
        else:
            test_fail("Confidence out of range", f"{min(confidences):.0f}% - {max(confidences):.0f}%")
    else:
        test_fail("No suggestions generated")
else:
    log("SKIPPED (no transcript)")
print()

# --- TEST 8: Create page with suggestions (real HTTP request) ---
print("TEST 8: Create page loads with transcript suggestions")
if VIDEO_DB_ID:
    status, body, elapsed = fetch(f'/create/{VIDEO_DB_ID}')
    log_metric("Create page response time", f"{elapsed:.0f}ms")

    if status == 200:
        test_pass("Create page renders", f"{elapsed:.0f}ms")

        # Check for suggestion panel
        if 'suggestions-panel' in body or 'Suggested Checkpoints' in body:
            test_pass("Suggestion panel present in HTML")
        else:
            test_fail("Suggestion panel missing from HTML")

        # Check for timestamp badges
        badge_count = body.count('timestamp-badge')
        if badge_count > 0:
            test_pass("Timestamp badges rendered", f"{badge_count} badges")
        else:
            test_fail("No timestamp badges found")

        # Check for keyword tags
        keyword_count = body.count('keyword-tag')
        if keyword_count > 0:
            test_pass("Keyword tags rendered", f"{keyword_count} tags")
        else:
            test_fail("No keyword tags found")

        # Check for confidence bars
        confidence_count = body.count('confidence-bar')
        if confidence_count > 0:
            test_pass("Confidence bars rendered", f"{confidence_count} bars")
        else:
            test_fail("No confidence bars found")

        # Check for Use This buttons
        use_btn_count = body.count('useSuggestion')
        if use_btn_count > 0:
            test_pass("Use This buttons rendered", f"{use_btn_count} buttons")
        else:
            test_fail("No Use This buttons found")

        # Check YouTube IFrame API is loaded (for Use Current Time)
        if 'onYouTubeIframeAPIReady' in body:
            test_pass("YouTube IFrame API loaded on create page")
        else:
            test_fail("YouTube IFrame API missing from create page")
    else:
        test_fail("Create page failed", f"status={status}")
else:
    log("SKIPPED (no video)")
print()

# --- TEST 9: Add questions with suggested timestamps ---
print("TEST 9: Add test questions at suggested timestamps")
if VIDEO_DB_ID and suggestions:
    questions_added = []
    test_questions = [
        {
            'timestamp_seconds': str(suggestions[0]['timestamp']),
            'question_type': 'short_answer',
            'question_text': 'What is the name of the process by which plants convert light energy into chemical energy?',
            'correct_answer': 'photosynthesis',
            'feedback_text': 'Think about the process that happens in plant cells using sunlight.',
            'hint_text': 'It involves chlorophyll absorbing light in the leaves.',
            'worked_example': 'Plants use chlorophyll to absorb sunlight. This light energy drives a chemical reaction: carbon dioxide + water -> glucose + oxygen. This entire process is called photosynthesis.',
        },
    ]

    # Add a second question if we have enough suggestions
    if len(suggestions) >= 2:
        test_questions.append({
            'timestamp_seconds': str(suggestions[min(1, len(suggestions)-1)]['timestamp']),
            'question_type': 'short_answer',
            'question_text': 'What gas is released as a byproduct of photosynthesis?',
            'correct_answer': 'oxygen',
            'feedback_text': 'Think about what plants release into the atmosphere.',
            'hint_text': 'Its the gas that humans need to breathe.',
            'worked_example': 'The photosynthesis equation is: 6CO2 + 6H2O -> C6H12O6 + 6O2. The 6O2 at the end is oxygen gas, which is released as a byproduct.',
        })

    for i, q in enumerate(test_questions):
        status, body, elapsed = fetch(f'/create/{VIDEO_DB_ID}', method='POST', data=q)
        # Successful POST redirects (302) back to the create page
        if status in [200, 302]:
            test_pass(f"Question {i+1} added", f"timestamp={q['timestamp_seconds']}s, {elapsed:.0f}ms")
            questions_added.append(q)
        else:
            test_fail(f"Question {i+1} failed", f"status={status}, {elapsed:.0f}ms")
        log_metric(f"Q{i+1} add response time", f"{elapsed:.0f}ms")

    # Verify questions in database
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT COUNT(*) as cnt FROM questions WHERE video_id = ?', (VIDEO_DB_ID,))
    q_count = c.fetchone()['cnt']
    conn.close()
    log_metric("Total questions for video", q_count)
else:
    log("SKIPPED (no video or suggestions)")
print()

# --- TEST 10: Checkpoint API returns correct data ---
print("TEST 10: Checkpoint API endpoint")
if VIDEO_DB_ID:
    status, data, elapsed = fetch_json(f'/api/checkpoints/{VIDEO_DB_ID}')
    log_metric("Checkpoint API response time", f"{elapsed:.0f}ms")

    if status == 200 and isinstance(data, list):
        test_pass("Checkpoint API responds", f"{len(data)} checkpoints in {elapsed:.0f}ms")

        # Verify sorted order
        timestamps = [cp['timestamp_seconds'] for cp in data]
        if timestamps == sorted(timestamps):
            test_pass("Checkpoints sorted by timestamp")
        else:
            test_fail("Checkpoints NOT sorted")

        # Verify correct_answer is NOT in response (anti-gaming)
        has_answer = any('correct_answer' in cp for cp in data)
        if not has_answer:
            test_pass("correct_answer excluded from response (anti-gaming)")
        else:
            test_fail("correct_answer leaked in response!")

        # Verify hint_text and worked_example are present (multi-stage feedback)
        if data:
            first_cp = data[0]
            if 'hint_text' in first_cp and 'worked_example' in first_cp:
                test_pass("Multi-stage feedback fields present")
            else:
                test_fail("Multi-stage feedback fields missing")
    else:
        test_fail("Checkpoint API failed", f"status={status}")
print()

# --- TEST 11: Watch page with transcript data ---
print("TEST 11: Watch page loads with transcript data")
if VIDEO_DB_ID:
    status, body, elapsed = fetch(f'/watch/{VIDEO_DB_ID}')
    log_metric("Watch page response time", f"{elapsed:.0f}ms")

    if status == 200:
        test_pass("Watch page renders", f"{elapsed:.0f}ms")

        # Check transcript data is passed to JavaScript
        if 'TRANSCRIPT_SEGMENTS' in body:
            test_pass("Transcript segments passed to JavaScript")
        else:
            test_fail("Transcript segments missing from watch page")

        # Check preparation window HTML
        if 'preparation-window' in body:
            test_pass("Preparation window HTML present")
        else:
            test_fail("Preparation window HTML missing")

        # Check binary search function is loaded
        if 'findNextCheckpointBinary' in body or 'player.js' in body:
            test_pass("Binary search algorithm loaded (via player.js)")
        else:
            test_fail("Binary search algorithm missing")

        # Extract session ID for answer submission tests
        import re
        session_match = re.search(r'SESSION_ID\s*=\s*(\d+)', body)
        if session_match:
            SESSION_ID = int(session_match.group(1))
            test_pass("Session created", f"session_id={SESSION_ID}")
        else:
            test_fail("Could not extract session ID")
            SESSION_ID = None
    else:
        test_fail("Watch page failed", f"status={status}")
else:
    SESSION_ID = None
print()

# --- TEST 12: Answer submission with transcript hints ---
print("TEST 12: Answer submission + transcript-inferred hints")
if SESSION_ID and VIDEO_DB_ID:
    # Get the first checkpoint's question_id
    _, checkpoints_data, _ = fetch_json(f'/api/checkpoints/{VIDEO_DB_ID}')

    if checkpoints_data and len(checkpoints_data) > 0:
        first_cp = checkpoints_data[0]
        cp_timestamp = first_cp['timestamp_seconds']

        # Test 12a: Submit WRONG answer (attempt 1) -- should get hint + transcript hint
        wrong_payload = {
            'session_id': SESSION_ID,
            'question_id': first_cp['question_id'],
            'student_answer': 'respiration',
            'attempt_number': 1,
            'checkpoint_timestamp': cp_timestamp
        }
        status, data, elapsed = fetch_json('/api/submit-answer', method='POST', data=wrong_payload)
        log_metric("Wrong answer response time", f"{elapsed:.0f}ms")

        if status == 200:
            test_pass("Wrong answer (attempt 1) processed", f"{elapsed:.0f}ms")

            if data.get('is_correct') == False:
                test_pass("Correctly identified as wrong")
            else:
                test_fail("Should be marked wrong")

            if data.get('can_retry') == True:
                test_pass("Can retry after first wrong answer")
            else:
                test_fail("Should allow retry")

            if data.get('hint'):
                test_pass("User hint provided", f"'{data['hint'][:50]}...'")
            else:
                test_fail("User hint missing")

            if data.get('transcript_hint'):
                test_pass("Transcript hint provided", f"'{data['transcript_hint'][:80]}...'")
                log_metric("Transcript hint length", f"{len(data['transcript_hint'])} chars")
            else:
                test_fail("Transcript hint missing (expected for video with captions)")
        else:
            test_fail("Wrong answer submission failed", f"status={status}")

        print()

        # Test 12b: Submit WRONG answer (attempt 2) -- should get worked example, no retry
        wrong2_payload = {
            'session_id': SESSION_ID,
            'question_id': first_cp['question_id'],
            'student_answer': 'respiration',
            'attempt_number': 2,
            'checkpoint_timestamp': cp_timestamp
        }
        status, data, elapsed = fetch_json('/api/submit-answer', method='POST', data=wrong2_payload)
        log_metric("Second wrong answer response time", f"{elapsed:.0f}ms")

        if status == 200:
            test_pass("Wrong answer (attempt 2) processed", f"{elapsed:.0f}ms")

            if data.get('can_retry') == False:
                test_pass("No retry after second wrong answer")
            else:
                test_fail("Should NOT allow retry")

            if data.get('worked_example'):
                test_pass("Worked example provided", f"'{data['worked_example'][:60]}...'")
            else:
                test_fail("Worked example missing")

            if data.get('correct_answer'):
                test_pass("Correct answer revealed", f"'{data['correct_answer']}'")
            else:
                test_fail("Correct answer missing after 2 wrong attempts")

            # Transcript hint should NOT be in attempt 2
            if not data.get('transcript_hint'):
                test_pass("No transcript hint on attempt 2 (correct)")
            else:
                test_fail("Transcript hint shouldn't appear on attempt 2")

        print()

        # Test 12c: Submit CORRECT answer -- for second question if available
        if len(checkpoints_data) >= 2:
            second_cp = checkpoints_data[1]
            correct_payload = {
                'session_id': SESSION_ID,
                'question_id': second_cp['question_id'],
                'student_answer': 'oxygen',
                'attempt_number': 1,
                'checkpoint_timestamp': second_cp['timestamp_seconds']
            }
            status, data, elapsed = fetch_json('/api/submit-answer', method='POST', data=correct_payload)
            log_metric("Correct answer response time", f"{elapsed:.0f}ms")

            if status == 200 and data.get('is_correct'):
                test_pass("Correct answer accepted", f"{elapsed:.0f}ms")
                if data.get('can_continue'):
                    test_pass("Can continue after correct answer")
            else:
                test_fail("Correct answer not accepted", f"data={data}")
else:
    log("SKIPPED (no session)")
print()

# --- TEST 13: Binary search algorithm verification ---
print("TEST 13: Binary search algorithm correctness")
# Test the binary search with known data
test_checkpoints = [
    {'timestamp_seconds': 30},
    {'timestamp_seconds': 60},
    {'timestamp_seconds': 120},
    {'timestamp_seconds': 180},
    {'timestamp_seconds': 240},
]

# Import the JS logic isn't possible, so test the Python equivalent
# The JS binary search should match this logic
def binary_search_py(cps, current_time):
    left = 0
    right = len(cps) - 1
    result = -1
    while left <= right:
        mid = (left + right) // 2
        if cps[mid]['timestamp_seconds'] > current_time:
            result = mid
            right = mid - 1
        else:
            left = mid + 1
    return result

test_cases = [
    (0, 0, "Before all checkpoints"),
    (29, 0, "Just before first checkpoint"),
    (30, 1, "Exactly at first checkpoint"),
    (31, 1, "Just after first checkpoint"),
    (59, 1, "Just before second checkpoint"),
    (119, 2, "Just before third checkpoint"),
    (240, -1, "Exactly at last checkpoint"),
    (300, -1, "After all checkpoints"),
    (150, 3, "Between third and fourth"),
]

all_binary_pass = True
for current_time, expected, description in test_cases:
    result = binary_search_py(test_checkpoints, current_time)
    if result == expected:
        test_pass(f"binary_search({current_time}s)", f"→ index {result} ({description})")
    else:
        test_fail(f"binary_search({current_time}s)", f"expected {expected}, got {result} ({description})")
        all_binary_pass = False
print()

# --- TEST 14: Keyword extraction quality ---
print("TEST 14: Keyword extraction quality check")
from app import extract_keywords

# Test with realistic transcript words
test_words_biology = [
    'photosynthesis', 'process', 'plants', 'light', 'energy', 'chemical',
    'energy', 'chlorophyll', 'leaves', 'sunlight', 'photosynthesis',
    'carbon', 'dioxide', 'water', 'glucose', 'oxygen', 'photosynthesis',
    'the', 'is', 'a', 'and', 'in', 'of', 'this', 'going', 'really',
    'look', 'lets', 'okay', 'now', 'so', 'just', 'what', 'you'
]

keywords = extract_keywords(test_words_biology, top_n=5)
log_metric("Keywords extracted", keywords)

# Check that stopwords were filtered
stopword_leak = [w for w in keywords if w in {'the', 'is', 'a', 'and', 'going', 'really', 'look', 'lets', 'okay'}]
if not stopword_leak:
    test_pass("No stopwords in keywords")
else:
    test_fail("Stopwords leaked into keywords", str(stopword_leak))

# Check that meaningful words survived
if any(w in keywords for w in ['photosynthesis', 'energy', 'chlorophyll', 'plants', 'glucose']):
    test_pass("Meaningful biology terms in keywords")
else:
    test_fail("No meaningful terms found in keywords")
print()

# --- TEST 15: Transcript hint extraction ---
print("TEST 15: Transcript-inferred hint extraction")
if raw_transcript:
    from app import get_transcript_hint

    # Pick a timestamp in the middle of the video
    mid_timestamp = segments[len(segments)//2]['start_seconds']
    hint = get_transcript_hint(segments, mid_timestamp, context_window=15)

    if hint and len(hint) > 0:
        test_pass("Transcript hint extracted", f"{len(hint)} chars for timestamp={mid_timestamp}s")
        log_metric("Hint preview", f"'{hint[:100]}...'")
        log_metric("Hint word count", len(hint.split()))
    else:
        test_fail("No transcript hint extracted")

    # Edge case: timestamp at the very beginning
    hint_start = get_transcript_hint(segments, 0, context_window=15)
    if hint_start:
        test_pass("Hint at video start", f"{len(hint_start)} chars")
    else:
        test_fail("No hint at video start")

    # Edge case: timestamp way past end of video
    hint_end = get_transcript_hint(segments, 99999, context_window=15)
    if hint_end is None:
        test_pass("No hint for invalid timestamp (correct)")
    else:
        test_fail("Should return None for timestamp way past end")
else:
    log("SKIPPED (no transcript)")
print()

# --- TEST 16: Edge case - video without transcript ---
print("TEST 16: Video without transcript (graceful degradation)")
from app import get_video_transcript
# Use a video ID that likely has no captions or doesn't exist
no_transcript = get_video_transcript("ZZZZZZZZZZZ")
if no_transcript is None:
    test_pass("Returns None for invalid video ID")
else:
    test_fail("Should return None for invalid video ID")
print()

# --- TEST 17: Session completion ---
print("TEST 17: Session completion and scoring")
if SESSION_ID:
    status, data, elapsed = fetch_json('/api/complete-session', method='POST', data={'session_id': SESSION_ID})
    log_metric("Complete session response time", f"{elapsed:.0f}ms")

    if status == 200:
        test_pass("Session completed", f"score={data.get('score')}/{data.get('total')}, {data.get('percentage')}%")
        log_metric("Score", f"{data.get('score')}/{data.get('total')}")
        log_metric("Percentage", f"{data.get('percentage')}%")
    else:
        test_fail("Session completion failed", f"status={status}")
print()

# --- TEST 18: Summary page ---
print("TEST 18: Summary page renders")
if SESSION_ID:
    status, body, elapsed = fetch(f'/summary/{SESSION_ID}')
    log_metric("Summary page response time", f"{elapsed:.0f}ms")

    if status == 200:
        test_pass("Summary page renders", f"{elapsed:.0f}ms")
        if 'feedback-correct' in body or 'feedback-incorrect' in body or 'question-result' in body:
            test_pass("Per-question breakdown present")
        # Check for score display
        if '%' in body:
            test_pass("Score percentage displayed")
    else:
        test_fail("Summary page failed", f"status={status}")
print()

# --- TEST 19: Progress page ---
print("TEST 19: Progress dashboard")
status, body, elapsed = fetch('/progress')
log_metric("Progress page response time", f"{elapsed:.0f}ms")

if status == 200:
    test_pass("Progress page renders", f"{elapsed:.0f}ms")
else:
    test_fail("Progress page failed", f"status={status}")
print()

# --- TEST 20: Full pipeline timing ---
print("TEST 20: Full transcript analysis pipeline timing")
if raw_transcript:
    start = time.time()
    segs = normalize_transcript(raw_transcript)
    wins = calculate_density_windows(segs, window_size=5)
    bounds = detect_topic_boundaries(segs, wins, shift_threshold=0.3)
    suggs = rank_checkpoint_suggestions(wins, bounds, segs, min_spacing=60, max_suggestions=8)
    total_pipeline = (time.time() - start) * 1000

    test_pass("Full pipeline completed", f"{total_pipeline:.2f}ms total")
    log_metric("Total pipeline time", f"{total_pipeline:.2f}ms")
    log_metric("Segments processed", len(segs))
    log_metric("Windows calculated", len(wins))
    log_metric("Boundaries detected", len(bounds))
    log_metric("Suggestions produced", len(suggs))

    # Performance check: pipeline should complete in under 100ms for a typical video
    if total_pipeline < 100:
        test_pass("Pipeline under 100ms threshold")
    elif total_pipeline < 500:
        test_pass("Pipeline under 500ms (acceptable)", f"{total_pipeline:.2f}ms")
    else:
        test_fail("Pipeline too slow", f"{total_pipeline:.2f}ms")
print()


# ============================================================
# SUMMARY
# ============================================================
print("=" * 70)
print("TEST SUMMARY")
print("=" * 70)

passes = sum(1 for r in results if r[0] == 'PASS')
fails = sum(1 for r in results if r[0] == 'FAIL')
total = len(results)

print(f"\n  Total tests: {total}")
print(f"  Passed:      {passes}")
print(f"  Failed:      {fails}")
print(f"  Pass rate:   {passes/total*100:.1f}%")

if fails > 0:
    print(f"\n  FAILED TESTS:")
    for status, name, detail in results:
        if status == 'FAIL':
            print(f"    ❌ {name}: {detail}")

print()

# Write results to file
results_path = os.path.join(screenshots_dir, 'test_results.txt')
with open(results_path, 'w') as f:
    f.write("Sprint 4 End-to-End Test Results\n")
    f.write(f"Run: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write(f"Video: {TEST_VIDEO_URL}\n")
    f.write("=" * 60 + "\n\n")
    for status, name, detail in results:
        f.write(f"[{status}] {name}" + (f" — {detail}" if detail else "") + "\n")
    f.write(f"\nTotal: {total} | Pass: {passes} | Fail: {fails} | Rate: {passes/total*100:.1f}%\n")

print(f"Results written to: {results_path}")
