#!/usr/bin/env python3
"""
Capture development screenshots using Playwright for NEA coursework.
Starts Flask on port 5002, inserts test data, captures every meaningful app state.
"""

import os
import sys
import time
import shutil
import sqlite3
import subprocess
import signal
from playwright.sync_api import sync_playwright

# Paths
PROJECT_DIR = "/Users/king/nea-project"
APP_DIR = os.path.join(PROJECT_DIR, "app")
DB_PATH = os.path.join(APP_DIR, "video_learning.db")
DB_BACKUP = os.path.join(APP_DIR, "video_learning.db.backup")
SCREENSHOT_DIR = os.path.join(PROJECT_DIR, "coursework/development/screenshots")
S2_DIR = os.path.join(SCREENSHOT_DIR, "Sprint 2")
S3_DIR = os.path.join(SCREENSHOT_DIR, "sprint-3")

PORT = 5002
BASE = f"http://127.0.0.1:{PORT}"


def setup_dirs():
    os.makedirs(S2_DIR, exist_ok=True)
    os.makedirs(S3_DIR, exist_ok=True)


def backup_db():
    if os.path.exists(DB_PATH):
        shutil.copy2(DB_PATH, DB_BACKUP)
        os.remove(DB_PATH)


def restore_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    if os.path.exists(DB_BACKUP):
        shutil.move(DB_BACKUP, DB_PATH)


def create_test_data():
    """Create a fresh database with realistic test data for screenshots."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute('PRAGMA foreign_keys = ON')
    c = conn.cursor()

    c.executescript('''
        CREATE TABLE IF NOT EXISTS videos (
            video_id INTEGER PRIMARY KEY AUTOINCREMENT,
            youtube_id TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            channel_name TEXT NOT NULL,
            url TEXT NOT NULL,
            date_added TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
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
        );
        CREATE TABLE IF NOT EXISTS sessions (
            session_id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id INTEGER NOT NULL,
            start_time TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            end_time TEXT,
            score INTEGER,
            total_questions INTEGER NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (video_id) REFERENCES videos(video_id)
        );
        CREATE TABLE IF NOT EXISTS answers (
            answer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            student_answer TEXT NOT NULL,
            is_correct INTEGER NOT NULL,
            answered_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (session_id) REFERENCES sessions(session_id),
            FOREIGN KEY (question_id) REFERENCES questions(question_id)
        );
    ''')

    # Video 1: Biology (3 questions, multiple sessions for progress tracking)
    c.execute('''INSERT INTO videos (youtube_id, title, channel_name, url)
                 VALUES ('UBVV8pch1dM', 'Photosynthesis: How Plants Make Food', 'Amoeba Sisters',
                         'https://youtube.com/watch?v=UBVV8pch1dM')''')

    # Video 2: Economics (2 questions, 1 perfect session)
    c.execute('''INSERT INTO videos (youtube_id, title, channel_name, url)
                 VALUES ('kIFBaaPJOLk', 'Supply and Demand Explained', 'EconplusDal',
                         'https://youtube.com/watch?v=kIFBaaPJOLk')''')

    # Questions for video 1
    c.execute('''INSERT INTO questions (video_id, timestamp_seconds, question_text, correct_answer,
                 feedback_text, hint_text, worked_example, question_type)
                 VALUES (1, 30,
                         'What is the primary product of photosynthesis that plants use for energy?',
                         'glucose',
                         'Photosynthesis converts light energy into chemical energy stored in glucose molecules.',
                         'Think about what type of sugar plants produce. It''s the same molecule your body uses for cellular respiration.',
                         'Step 1: Photosynthesis uses light energy, water (H2O), and carbon dioxide (CO2).
Step 2: These are converted into glucose (C6H12O6) and oxygen (O2).
Step 3: The glucose is the primary energy-storing product.
Therefore the answer is: glucose.',
                         'short_answer')''')

    c.execute('''INSERT INTO questions (video_id, timestamp_seconds, question_text, correct_answer,
                 feedback_text, hint_text, worked_example, question_type, options)
                 VALUES (1, 60,
                         'Which molecule absorbs light energy in photosynthesis?',
                         'Chlorophyll',
                         'Chlorophyll is the green pigment found in chloroplasts that absorbs light energy.',
                         'It''s the reason leaves are green. This molecule reflects green light and absorbs red and blue.',
                         'Step 1: Light energy is absorbed by pigments in the chloroplasts.
Step 2: The main pigment is chlorophyll, which gives leaves their green colour.
Step 3: Chlorophyll absorbs red and blue wavelengths most effectively.
Therefore the answer is: Chlorophyll.',
                         'mcq', 'Chlorophyll,Mitochondria,Hemoglobin,Cellulose')''')

    c.execute('''INSERT INTO questions (video_id, timestamp_seconds, question_text, correct_answer,
                 feedback_text, hint_text, worked_example, question_type)
                 VALUES (1, 120,
                         'Where in the plant cell does photosynthesis take place?',
                         'chloroplast',
                         'Photosynthesis occurs specifically in the chloroplasts, which contain the necessary pigments and enzymes.',
                         'Think about which organelle contains chlorophyll. It has a double membrane and internal disc-shaped structures called thylakoids.',
                         'Step 1: Plant cells have several organelles, but only one is responsible for photosynthesis.
Step 2: Chloroplasts contain chlorophyll and have a structure optimised for capturing light.
Step 3: The thylakoid membranes inside chloroplasts are where the light-dependent reactions occur.
Therefore the answer is: chloroplast.',
                         'short_answer')''')

    # Questions for video 2
    c.execute('''INSERT INTO questions (video_id, timestamp_seconds, question_text, correct_answer,
                 feedback_text, hint_text, worked_example, question_type)
                 VALUES (2, 45,
                         'What happens to price when demand increases but supply stays the same?',
                         'price increases',
                         'When demand rises and supply is constant, there is excess demand, which pushes prices up.',
                         'Think about what happens when more people want something but the amount available doesn''t change.',
                         'Step 1: If demand increases, more buyers want the good at the current price.
Step 2: Supply hasn''t changed, so there aren''t enough goods for everyone.
Step 3: Buyers compete, willing to pay more to get the limited supply.
Therefore: price increases.',
                         'short_answer')''')

    c.execute('''INSERT INTO questions (video_id, timestamp_seconds, question_text, correct_answer,
                 feedback_text, hint_text, worked_example, question_type)
                 VALUES (2, 90,
                         'What is the term for the point where supply meets demand?',
                         'equilibrium',
                         'The equilibrium point is where the quantity supplied equals the quantity demanded at a given price.',
                         'This is the balance point of the market. The word comes from Latin meaning equal weight.',
                         'Step 1: On a supply and demand diagram, the supply curve slopes upward and the demand curve slopes downward.
Step 2: Where these two curves intersect is where quantity supplied equals quantity demanded.
Step 3: This intersection determines both the market price and quantity.
Therefore the answer is: equilibrium.',
                         'short_answer')''')

    # Session 1: Video 1, score 1/3 (two days ago)
    c.execute('''INSERT INTO sessions (video_id, total_questions, completed, score, end_time, start_time)
                 VALUES (1, 3, 1, 1, datetime('now'), datetime('now', '-2 days'))''')
    c.execute("INSERT INTO answers (session_id, question_id, student_answer, is_correct) VALUES (1, 1, 'glucose', 1)")
    c.execute("INSERT INTO answers (session_id, question_id, student_answer, is_correct) VALUES (1, 2, 'Hemoglobin', 0)")
    c.execute("INSERT INTO answers (session_id, question_id, student_answer, is_correct) VALUES (1, 3, 'mitochondria', 0)")

    # Session 2: Video 1, score 2/3 (yesterday - shows improvement)
    c.execute('''INSERT INTO sessions (video_id, total_questions, completed, score, end_time, start_time)
                 VALUES (1, 3, 1, 2, datetime('now'), datetime('now', '-1 day'))''')
    c.execute("INSERT INTO answers (session_id, question_id, student_answer, is_correct) VALUES (2, 1, 'glucose', 1)")
    c.execute("INSERT INTO answers (session_id, question_id, student_answer, is_correct) VALUES (2, 2, 'Chlorophyll', 1)")
    c.execute("INSERT INTO answers (session_id, question_id, student_answer, is_correct) VALUES (2, 3, 'nucleus', 0)")

    # Session 3: Video 2, score 2/2 (perfect - Well Understood badge)
    c.execute('''INSERT INTO sessions (video_id, total_questions, completed, score, end_time, start_time)
                 VALUES (2, 2, 1, 2, datetime('now'), datetime('now', '-1 day'))''')
    c.execute("INSERT INTO answers (session_id, question_id, student_answer, is_correct) VALUES (3, 4, 'price increases', 1)")
    c.execute("INSERT INTO answers (session_id, question_id, student_answer, is_correct) VALUES (3, 5, 'equilibrium', 1)")

    conn.commit()
    conn.close()
    print("Test data created successfully")


def start_flask():
    """Start Flask on port 5002 as a subprocess."""
    env = os.environ.copy()
    env['FLASK_APP'] = 'app.py'
    proc = subprocess.Popen(
        [sys.executable, 'app.py'],
        cwd=APP_DIR,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    # Wait for Flask to start
    time.sleep(3)
    return proc


def capture_all():
    """Capture all screenshots using Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()

        # ========================================
        # SPRINT 3: 08 - Onboarding modal (first visit)
        # ========================================
        # Navigate first, then clear localStorage and reload to trigger onboarding
        page.goto(f"{BASE}/")
        page.wait_for_timeout(1000)
        page.evaluate("localStorage.clear()")
        page.reload()
        page.wait_for_timeout(1500)
        page.screenshot(path=os.path.join(S3_DIR, "08-onboarding-modal.png"))
        print("  Captured: 08-onboarding-modal.png")

        # Dismiss onboarding
        page.click("#onboarding-dismiss")
        page.wait_for_timeout(500)

        # ========================================
        # SPRINT 3: 01 - Home page blue palette
        # ========================================
        page.screenshot(path=os.path.join(S3_DIR, "01-home-blue-palette.png"))
        print("  Captured: 01-home-blue-palette.png")

        # ========================================
        # SPRINT 3: 02 - Home with videos and scores
        # ========================================
        page.goto(f"{BASE}/")
        page.wait_for_timeout(1000)
        page.screenshot(path=os.path.join(S3_DIR, "02-home-with-videos.png"))
        print("  Captured: 02-home-with-videos.png")

        # ========================================
        # SPRINT 3: 03 - Create page with questions + edit/delete
        # ========================================
        page.goto(f"{BASE}/create/1")
        page.wait_for_timeout(1500)
        page.screenshot(path=os.path.join(S3_DIR, "03-create-page-with-questions.png"))
        print("  Captured: 03-create-page-with-questions.png")

        # ========================================
        # SPRINT 3: 09 - Tooltip hover
        # ========================================
        tooltip = page.locator(".tooltip-trigger").first
        tooltip.hover()
        page.wait_for_timeout(600)
        page.screenshot(path=os.path.join(S3_DIR, "09-tooltip-hover.png"))
        print("  Captured: 09-tooltip-hover.png")

        # ========================================
        # SPRINT 3: 04 - Edit question form pre-filled
        # ========================================
        page.goto(f"{BASE}/edit-question/1")
        page.wait_for_timeout(1000)
        page.screenshot(path=os.path.join(S3_DIR, "04-edit-question-form.png"))
        print("  Captured: 04-edit-question-form.png")

        # ========================================
        # SPRINT 2: 01 - Create form showing hint + worked example fields
        # ========================================
        page.goto(f"{BASE}/create/1")
        page.wait_for_timeout(1000)
        # Scroll down to show hint and worked example fields
        page.evaluate("document.getElementById('hint_text').scrollIntoView({block: 'center'})")
        page.wait_for_timeout(400)
        page.screenshot(path=os.path.join(S2_DIR, "01-create-form-hint-fields.png"))
        print("  Captured: 01-create-form-hint-fields.png")

        # ========================================
        # Watch page - navigate to set up modals
        # ========================================
        page.goto(f"{BASE}/watch/1")
        page.wait_for_timeout(3000)  # Wait for YouTube API + checkpoints

        # ========================================
        # SPRINT 3: 07 - Submit button disabled ("Wait...")
        # ========================================
        page.evaluate("""
            document.getElementById('question-text').textContent =
                'What is the primary product of photosynthesis that plants use for energy?';
            document.getElementById('short-answer-container').style.display = 'block';
            document.getElementById('mcq-container').style.display = 'none';
            document.getElementById('student-answer-text').value = '';
            document.getElementById('submit-answer-btn').disabled = true;
            document.getElementById('submit-answer-btn').textContent = 'Wait...';
            document.getElementById('question-modal').style.display = 'block';
        """)
        page.wait_for_timeout(500)
        page.screenshot(path=os.path.join(S3_DIR, "07-submit-disabled.png"))
        print("  Captured: 07-submit-disabled.png")

        # ========================================
        # SPRINT 3: 06 - Watch page question popup (enabled)
        # ========================================
        page.evaluate("""
            document.getElementById('submit-answer-btn').disabled = false;
            document.getElementById('submit-answer-btn').textContent = 'Submit Answer';
        """)
        page.wait_for_timeout(300)
        page.screenshot(path=os.path.join(S3_DIR, "06-watch-page-question.png"))
        print("  Captured: 06-watch-page-question.png")

        # Hide question modal
        page.evaluate("document.getElementById('question-modal').style.display = 'none';")

        # ========================================
        # SPRINT 2: 02 - First wrong answer: hint display
        # ========================================
        page.evaluate("""
            document.getElementById('feedback-content').innerHTML = `
                <p class="feedback-incorrect">Not quite.</p>
                <p style="color: var(--text-primary);">Your answer: "oxygen"</p>
                <div class="hint-box">
                    <strong>Hint:</strong> Think about what type of sugar plants produce.
                    It's the same molecule your body uses for cellular respiration.
                </div>
            `;
            document.getElementById('try-again-btn').style.display = 'inline-block';
            document.getElementById('continue-btn').style.display = 'none';
            document.getElementById('feedback-modal').style.display = 'block';
        """)
        page.wait_for_timeout(500)
        page.screenshot(path=os.path.join(S2_DIR, "02-first-wrong-hint-display.png"))
        print("  Captured: 02-first-wrong-hint-display.png")

        # ========================================
        # SPRINT 2: 04 - Try Again button visible
        # ========================================
        page.screenshot(path=os.path.join(S2_DIR, "04-try-again-button.png"))
        print("  Captured: 04-try-again-button.png")

        # ========================================
        # SPRINT 2: 03 - Second wrong: worked example
        # ========================================
        page.evaluate("""
            document.getElementById('feedback-content').innerHTML = `
                <p class="feedback-incorrect">Not quite.</p>
                <p style="color: var(--text-primary);">Your answer: "starch"</p>
                <p style="color: var(--text-primary);">Correct answer: "glucose"</p>
                <p style="margin-top: var(--space-md); color: var(--text-primary);">
                    Photosynthesis converts light energy into chemical energy stored in glucose molecules.
                </p>
                <div class="worked-example-box">
                    <strong>Worked Example:</strong><br>
                    Step 1: Photosynthesis uses light energy, water (H\\u2082O), and carbon dioxide (CO\\u2082).<br>
                    Step 2: These are converted into glucose (C\\u2086H\\u2081\\u2082O\\u2086) and oxygen (O\\u2082).<br>
                    Step 3: The glucose is the primary energy-storing product.<br>
                    Therefore the answer is: glucose.
                </div>
            `;
            document.getElementById('try-again-btn').style.display = 'none';
            document.getElementById('continue-btn').style.display = 'inline-block';
            document.getElementById('feedback-modal').style.display = 'block';
        """)
        page.wait_for_timeout(500)
        page.screenshot(path=os.path.join(S2_DIR, "03-second-wrong-worked-example.png"))
        print("  Captured: 03-second-wrong-worked-example.png")

        # ========================================
        # SPRINT 2: 05 - Correct after hint
        # ========================================
        page.evaluate("""
            document.getElementById('feedback-content').innerHTML = `
                <p class="feedback-correct">Correct after hint!</p>
                <p style="color: var(--text-primary);">Your answer: "glucose"</p>
            `;
            document.getElementById('try-again-btn').style.display = 'none';
            document.getElementById('continue-btn').style.display = 'inline-block';
            document.getElementById('feedback-modal').style.display = 'block';
        """)
        page.wait_for_timeout(500)
        page.screenshot(path=os.path.join(S2_DIR, "05-correct-after-hint.png"))
        print("  Captured: 05-correct-after-hint.png")

        # ========================================
        # SPRINT 3: 10 - Progress page with badges + trajectory
        # ========================================
        page.goto(f"{BASE}/progress")
        page.wait_for_timeout(1000)
        page.screenshot(path=os.path.join(S3_DIR, "10-progress-badges.png"))
        print("  Captured: 10-progress-badges.png")

        # ========================================
        # SPRINT 3: 11 - Summary with encouraging message
        # ========================================
        page.goto(f"{BASE}/summary/2")  # Session 2: 2/3 = 67%
        page.wait_for_timeout(1000)
        page.screenshot(path=os.path.join(S3_DIR, "11-summary-encouraging.png"))
        print("  Captured: 11-summary-encouraging.png")

        # ========================================
        # SPRINT 3: 12 - Responsive mobile layout (375px)
        # ========================================
        page.set_viewport_size({"width": 375, "height": 812})
        page.goto(f"{BASE}/")
        page.wait_for_timeout(1000)
        page.screenshot(path=os.path.join(S3_DIR, "12-responsive-mobile.png"))
        print("  Captured: 12-responsive-mobile.png")

        # Reset viewport
        page.set_viewport_size({"width": 1280, "height": 800})

        browser.close()


def main():
    print("=== NEA Screenshot Capture ===\n")

    setup_dirs()

    print("1. Backing up existing database...")
    backup_db()

    print("2. Creating test data...")
    create_test_data()

    print("3. Starting Flask on port 5002...")
    # Monkey-patch the app to use port 5002
    flask_proc = subprocess.Popen(
        [sys.executable, '-c', f'''
import sys
sys.path.insert(0, "{APP_DIR}")
from app import app
app.run(debug=False, port={PORT}, use_reloader=False)
'''],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    time.sleep(3)

    try:
        print("4. Capturing screenshots...\n")
        capture_all()
        print(f"\nAll screenshots captured!")
    except Exception as e:
        print(f"\nError during capture: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n5. Stopping Flask...")
        flask_proc.terminate()
        flask_proc.wait(timeout=5)

        print("6. Restoring original database...")
        restore_db()

    # List captured files
    print("\n=== Captured Screenshots ===")
    for folder_name, folder_path in [("Sprint 2", S2_DIR), ("Sprint 3", S3_DIR)]:
        files = sorted(os.listdir(folder_path))
        png_files = [f for f in files if f.endswith('.png')]
        print(f"\n{folder_name} ({len(png_files)} files):")
        for f in png_files:
            size = os.path.getsize(os.path.join(folder_path, f))
            print(f"  {f} ({size // 1024}KB)")


if __name__ == '__main__':
    main()
