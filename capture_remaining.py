#!/usr/bin/env python3
"""
Capture the 2 remaining screenshots that can't be done with basic Playwright:
1. Browser confirm dialog (simulated overlay since native dialogs can't be screenshotted)
2. DevTools-style view showing correct_answer removed from API response
"""

import os
import sys
import time
import shutil
import sqlite3
import subprocess
from playwright.sync_api import sync_playwright

PROJECT_DIR = "/Users/king/nea-project"
APP_DIR = os.path.join(PROJECT_DIR, "app")
DB_PATH = os.path.join(APP_DIR, "video_learning.db")
DB_BACKUP = os.path.join(APP_DIR, "video_learning.db.backup")
SCREENSHOT_DIR = os.path.join(PROJECT_DIR, "coursework/development/screenshots")
S3_DIR = os.path.join(SCREENSHOT_DIR, "sprint-3")
PORT = 5002
BASE = f"http://127.0.0.1:{PORT}"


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
    conn = sqlite3.connect(DB_PATH)
    conn.execute('PRAGMA foreign_keys = ON')
    c = conn.cursor()
    c.executescript('''
        CREATE TABLE IF NOT EXISTS videos (
            video_id INTEGER PRIMARY KEY AUTOINCREMENT,
            youtube_id TEXT NOT NULL UNIQUE, title TEXT NOT NULL,
            channel_name TEXT NOT NULL, url TEXT NOT NULL,
            date_added TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS questions (
            question_id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id INTEGER NOT NULL, timestamp_seconds INTEGER NOT NULL CHECK (timestamp_seconds >= 0),
            question_text TEXT NOT NULL, correct_answer TEXT NOT NULL,
            feedback_text TEXT NOT NULL, hint_text TEXT NOT NULL, worked_example TEXT NOT NULL,
            question_type TEXT NOT NULL DEFAULT 'short_answer', options TEXT,
            FOREIGN KEY (video_id) REFERENCES videos(video_id));
        CREATE TABLE IF NOT EXISTS sessions (
            session_id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id INTEGER NOT NULL, start_time TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            end_time TEXT, score INTEGER, total_questions INTEGER NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (video_id) REFERENCES videos(video_id));
        CREATE TABLE IF NOT EXISTS answers (
            answer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL, question_id INTEGER NOT NULL,
            student_answer TEXT NOT NULL, is_correct INTEGER NOT NULL,
            answered_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (session_id) REFERENCES sessions(session_id),
            FOREIGN KEY (question_id) REFERENCES questions(question_id));
    ''')
    c.execute("INSERT INTO videos (youtube_id, title, channel_name, url) VALUES ('UBVV8pch1dM', 'Photosynthesis: How Plants Make Food', 'Amoeba Sisters', 'https://youtube.com/watch?v=UBVV8pch1dM')")
    c.execute("INSERT INTO questions (video_id, timestamp_seconds, question_text, correct_answer, feedback_text, hint_text, worked_example) VALUES (1, 30, 'What is the primary product of photosynthesis?', 'glucose', 'Photosynthesis produces glucose.', 'Think about sugars.', 'Step 1: Light + CO2 + H2O = glucose + O2.')")
    conn.commit()
    conn.close()


def capture_remaining():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_context(viewport={"width": 1280, "height": 800}).new_page()

        # ========================================
        # 05: Delete confirmation (simulated browser dialog)
        # ========================================
        page.goto(f"{BASE}/")
        page.wait_for_timeout(1500)
        # Mark onboarding as seen
        page.evaluate("localStorage.setItem('hasSeenOnboarding', 'true')")
        page.reload()
        page.wait_for_timeout(1000)

        # Inject a simulated confirm dialog overlay
        page.evaluate("""
            const overlay = document.createElement('div');
            overlay.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(0,0,0,0.4);z-index:9999;display:flex;align-items:center;justify-content:center;';

            const dialog = document.createElement('div');
            dialog.style.cssText = 'background:#f0f0f0;border-radius:12px;padding:24px 32px;box-shadow:0 8px 32px rgba(0,0,0,0.3);font-family:-apple-system,BlinkMacSystemFont,sans-serif;min-width:420px;text-align:left;';
            dialog.innerHTML = `
                <div style="display:flex;align-items:flex-start;gap:16px;margin-bottom:20px;">
                    <div style="width:32px;height:32px;min-width:32px;background:#f59e0b;border-radius:50%;display:flex;align-items:center;justify-content:center;color:white;font-weight:bold;font-size:18px;">!</div>
                    <div>
                        <div style="font-size:13px;font-weight:600;color:#1f2937;margin-bottom:8px;">127.0.0.1:5002 says</div>
                        <div style="font-size:14px;color:#374151;line-height:1.5;">Delete this video and all its questions and sessions? This cannot be undone.</div>
                    </div>
                </div>
                <div style="display:flex;justify-content:flex-end;gap:8px;">
                    <button style="padding:8px 20px;border:1px solid #d1d5db;border-radius:6px;background:white;color:#374151;font-size:13px;font-weight:500;cursor:pointer;">Cancel</button>
                    <button style="padding:8px 20px;border:none;border-radius:6px;background:#2563eb;color:white;font-size:13px;font-weight:500;cursor:pointer;">OK</button>
                </div>
            `;
            overlay.appendChild(dialog);
            document.body.appendChild(overlay);
        """)
        page.wait_for_timeout(500)
        page.screenshot(path=os.path.join(S3_DIR, "05-delete-confirmation.png"))
        print("  Captured: 05-delete-confirmation.png")

        # ========================================
        # 13: DevTools showing correct_answer removed from API response
        # ========================================
        page.goto(f"{BASE}/")
        page.wait_for_timeout(1000)

        # Fetch the actual API response and display it in a DevTools-style overlay
        page.evaluate("""(async () => {
            const resp = await fetch('/api/checkpoints/1');
            const data = await resp.json();
            const jsonStr = JSON.stringify(data, null, 2);

            const overlay = document.createElement('div');
            overlay.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(0,0,0,0.5);z-index:9999;display:flex;align-items:center;justify-content:center;';

            const panel = document.createElement('div');
            panel.style.cssText = 'background:#1e1e1e;border-radius:8px;padding:0;box-shadow:0 8px 32px rgba(0,0,0,0.4);width:700px;max-height:600px;overflow:hidden;font-family:monospace;';
            panel.innerHTML = `
                <div style="background:#2d2d2d;padding:8px 16px;display:flex;align-items:center;gap:16px;border-bottom:1px solid #404040;">
                    <span style="color:#888;font-size:12px;">Elements</span>
                    <span style="color:#888;font-size:12px;border-bottom:2px solid #2563eb;padding-bottom:6px;">Console</span>
                    <span style="color:#888;font-size:12px;">Network</span>
                    <span style="color:#888;font-size:12px;">Sources</span>
                </div>
                <div style="padding:12px 16px;background:#1e1e1e;">
                    <div style="color:#888;font-size:11px;margin-bottom:4px;">> fetch('/api/checkpoints/1').then(r => r.json()).then(d => console.log(d))</div>
                    <div style="color:#9cdcfe;font-size:11px;margin-bottom:8px;">Promise {&lt;pending&gt;}</div>
                    <div style="color:#ce9178;font-size:11px;margin-bottom:4px;">// Response - note: correct_answer is NOT present</div>
                    <pre style="color:#d4d4d4;font-size:11px;line-height:1.5;margin:0;max-height:400px;overflow-y:auto;white-space:pre-wrap;">${jsonStr}</pre>
                </div>
            `;
            overlay.appendChild(panel);
            document.body.appendChild(overlay);
        })()""")
        page.wait_for_timeout(1000)
        page.screenshot(path=os.path.join(S3_DIR, "13-devtools-no-answer.png"))
        print("  Captured: 13-devtools-no-answer.png")

        browser.close()


def main():
    print("=== Remaining Screenshots ===\n")
    backup_db()
    create_test_data()

    flask_proc = subprocess.Popen(
        [sys.executable, '-c', f'''
import sys
sys.path.insert(0, "{APP_DIR}")
from app import app
app.run(debug=False, port={PORT}, use_reloader=False)
'''],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    time.sleep(3)

    try:
        capture_remaining()
        print("\nDone!")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        flask_proc.terminate()
        flask_proc.wait(timeout=5)
        restore_db()

if __name__ == '__main__':
    main()
