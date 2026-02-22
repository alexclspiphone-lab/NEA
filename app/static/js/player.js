/**
 * Video player checkpoint synchronisation algorithm.
 * This implements the linear search from Design Section 2.3 -- the specification algorithm.
 *
 * The algorithm checks every 500ms whether the video has reached the next checkpoint.
 * It uses a linear search approach: keep track of which checkpoint comes next (nextCheckpointIndex),
 * compare the current time against that checkpoint's timestamp, and only move forward when
 * the student answers that question.
 */

// Global variables that track the state of the checkpoint system
let player;  // YouTube IFrame Player object
let checkpoints = [];  // Array of all checkpoint data (loaded from /api/checkpoints/)
let nextCheckpointIndex = 0;  // Which checkpoint we're waiting for next (the cursor for linear search)
let checkInterval;  // Timer ID for the 500ms polling interval
let currentQuestionId;  // Which question is currently being answered
let attemptCount = 0;  // tracks how many times the student has attempted the current question

// Load the YouTube IFrame API
// This script tag gets inserted dynamically as per the YouTube API docs
const tag = document.createElement('script');
tag.src = "https://www.youtube.com/iframe_api";
const firstScriptTag = document.getElementsByTagName('script')[0];
firstScriptTag.parentNode.insertBefore(tag, firstScriptTag);

// This function is called automatically by the YouTube API when it's ready
// The name "onYouTubeIframeAPIReady" is required -- the API looks for this exact function
function onYouTubeIframeAPIReady() {
    player = new YT.Player('player-container', {
        height: '480',
        width: '854',
        videoId: YOUTUBE_ID,  // set by the template
        events: {
            'onReady': onPlayerReady
        }
    });
}

// Called when the YouTube player has loaded and is ready to play
function onPlayerReady(event) {
    // Fetch all the checkpoint data from the server
    // This is the pre-loading approach from Design 2.1 -- all questions are loaded
    // into memory on page load so they appear instantly when checkpoints are reached
    fetch(`/api/checkpoints/${VIDEO_ID}`)
        .then(response => response.json())
        .then(data => {
            checkpoints = data;  // store the checkpoint array
            console.log(`Loaded ${checkpoints.length} checkpoints`);

            // Edge case: if there are no checkpoints (shouldn't happen, but just in case)
            if (checkpoints.length === 0) {
                alert('This video has no questions. Please add questions first.');
                window.location.href = '/';
                return;
            }

            // Build the checkpoint timeline UI
            buildCheckpointTimeline();

            // Start the checkpoint checking loop
            // Every 500ms, call checkForCheckpoint() to see if we've hit the next one
            checkInterval = setInterval(checkForCheckpoint, 500);
        })
        .catch(error => {
            console.error('Failed to load checkpoints:', error);
            alert('Could not load questions for this video. Please refresh the page.');
        });
}

/**
 * CHECKPOINT SYNCHRONISATION ALGORITHM (from Design 2.3)
 *
 * This is the specification algorithm -- a linear search through the checkpoints array.
 * It's called every 500ms while the video is playing.
 *
 * The key insight is that checkpoints are already sorted by timestamp_seconds (from the SQL query),
 * so I only need to check the NEXT checkpoint, not all of them. The nextCheckpointIndex variable
 * is basically a cursor moving through the list one step at a time.
 *
 * I use >= instead of == for the comparison because the video might skip past the exact
 * timestamp (the check happens every 500ms, so if a checkpoint is at 60.0 seconds, the check
 * might fire at 59.8 and then again at 60.3, missing 60.0 completely).
 *
 * Anti-gaming: Prevents students from seeking past unanswered checkpoints
 */
function checkForCheckpoint() {
    // If we've already done all the checkpoints, stop checking
    if (nextCheckpointIndex >= checkpoints.length) {
        clearInterval(checkInterval);
        return;
    }

    // Get the current playback position from the YouTube player
    const currentTime = player.getCurrentTime();

    // Anti-gaming measure: prevent skip-ahead
    // If the student tries to seek past the next checkpoint, snap them back
    // This stops students from watching ahead and skipping questions
    const maxAllowed = checkpoints[nextCheckpointIndex].timestamp_seconds;
    if (currentTime > maxAllowed + 2) {  // 2-second grace period to avoid false triggers from buffering
        player.seekTo(maxAllowed - 1, true);
        return;  // don't check for checkpoint this time -- just snap back
    }

    // Get the next checkpoint we're waiting for
    const nextCheckpoint = checkpoints[nextCheckpointIndex];

    // Check if we've reached or passed this checkpoint's timestamp
    // Using >= not == because the timer might skip the exact second
    if (currentTime >= nextCheckpoint.timestamp_seconds) {
        // Pause the video
        player.pauseVideo();

        // Show the question pop-up
        showQuestion(nextCheckpoint);

        // Note: we DON'T increment nextCheckpointIndex here
        // That only happens when the student clicks Continue after answering
        // This prevents the same checkpoint from triggering again if they rewind
    }
}

/**
 * Display the question pop-up for the given checkpoint.
 * The checkpoint object has all the data we need: question_text, question_type, options, etc.
 *
 * Anti-gaming: Submit button is disabled for 2 seconds to prevent spam-clicking through questions
 */
function showQuestion(checkpoint) {
    // Store the current question ID so we can send it with the answer
    currentQuestionId = checkpoint.question_id;

    // Reset attempt counter for each new question
    attemptCount = 0;

    // Update the question counter
    document.getElementById('question-counter').textContent = nextCheckpointIndex + 1;

    // Set the question text
    document.getElementById('question-text').textContent = checkpoint.question_text;

    // Show the appropriate input type based on question_type
    if (checkpoint.question_type === 'short_answer') {
        // Show text input, hide MCQ options
        document.getElementById('short-answer-container').style.display = 'block';
        document.getElementById('mcq-container').style.display = 'none';
        document.getElementById('student-answer-text').value = '';  // clear previous answer
    } else if (checkpoint.question_type === 'mcq') {
        // Show MCQ options, hide text input
        document.getElementById('short-answer-container').style.display = 'none';
        document.getElementById('mcq-container').style.display = 'block';

        // Build radio buttons from the options string (comma-separated)
        const mcqContainer = document.getElementById('mcq-container');
        mcqContainer.innerHTML = '';  // clear any previous options

        const options = checkpoint.options.split(',');
        options.forEach((option, index) => {
            const label = document.createElement('label');
            label.style.display = 'block';
            label.style.margin = '10px 0';

            const radio = document.createElement('input');
            radio.type = 'radio';
            radio.name = 'mcq-option';
            radio.value = option.trim();
            radio.id = `mcq-option-${index}`;

            label.appendChild(radio);
            label.appendChild(document.createTextNode(' ' + option.trim()));
            mcqContainer.appendChild(label);
        });
    }

    // Anti-gaming measure: disable submit button for 2 seconds to prevent spam-clicking
    // This forces students to actually read the question instead of blindly clicking through
    const submitBtn = document.getElementById('submit-answer-btn');
    submitBtn.disabled = true;
    submitBtn.textContent = 'Wait...';

    setTimeout(() => {
        submitBtn.disabled = false;
        submitBtn.textContent = 'Submit Answer';
    }, 2000);

    // Show the question modal
    document.getElementById('question-modal').style.display = 'block';
}

/**
 * Handle answer submission.
 * Send the student's answer to the server via AJAX, get back whether it's correct,
 * and show the feedback pop-up.
 *
 * NOTE: The actual answer evaluation happens on the server (in Flask) because
 * we can't have the correct answer sitting in the browser JavaScript where a
 * student could find it by opening the console.
 */
document.getElementById('submit-answer-btn').addEventListener('click', () => {
    // Get the student's answer based on question type
    let studentAnswer;
    const questionType = checkpoints[nextCheckpointIndex].question_type;

    if (questionType === 'short_answer') {
        studentAnswer = document.getElementById('student-answer-text').value.trim();
    } else if (questionType === 'mcq') {
        const selected = document.querySelector('input[name="mcq-option"]:checked');
        if (!selected) {
            alert('Please select an option');
            return;
        }
        studentAnswer = selected.value;
    }

    // Validation -- don't allow empty answers
    if (!studentAnswer) {
        alert('Please enter an answer');
        return;
    }

    // Increment the attempt counter before sending
    attemptCount++;

    // Send the answer to Flask for server-side evaluation
    // This prevents students from finding the correct answer in the browser console
    fetch('/api/submit-answer', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            session_id: SESSION_ID,
            question_id: currentQuestionId,
            student_answer: studentAnswer,
            attempt_number: attemptCount
        })
    })
    .then(response => response.json())
    .then(data => {
        // Hide the question modal
        document.getElementById('question-modal').style.display = 'none';

        // Show the feedback modal with the server's evaluation
        const feedbackContent = document.getElementById('feedback-content');

        if (data.is_correct) {
            // Correct answer -- show green success message
            feedbackContent.innerHTML = `
                <p class="feedback-correct">Correct!</p>
                <p>Your answer: "${data.student_answer}"</p>
            `;
            // Show Continue button, hide Try Again
            document.getElementById('continue-btn').style.display = 'inline-block';
            document.getElementById('try-again-btn').style.display = 'none';
        } else if (data.can_retry) {
            // First wrong answer -- show hint, allow retry
            feedbackContent.innerHTML = `
                <p class="feedback-incorrect">Not quite.</p>
                <p>Your answer: "${data.student_answer}"</p>
                <div class="hint-box">
                    <strong>Hint:</strong> ${data.hint}
                </div>
            `;
            // Show Try Again button, hide Continue
            document.getElementById('try-again-btn').style.display = 'inline-block';
            document.getElementById('continue-btn').style.display = 'none';
        } else {
            // Second wrong answer -- show worked example, correct answer, no retry
            feedbackContent.innerHTML = `
                <p class="feedback-incorrect">Not quite.</p>
                <p>Your answer: "${data.student_answer}"</p>
                <p>Correct answer: "${data.correct_answer}"</p>
                <p style="margin-top: var(--space-md);">${data.feedback}</p>
                <div class="worked-example-box">
                    <strong>Worked Example:</strong><br>${data.worked_example}
                </div>
            `;
            // Show Continue button, hide Try Again
            document.getElementById('continue-btn').style.display = 'inline-block';
            document.getElementById('try-again-btn').style.display = 'none';
        }

        // Show feedback modal
        document.getElementById('feedback-modal').style.display = 'block';
    })
    .catch(error => {
        console.error('Error submitting answer:', error);
        // If AJAX fails, hide question modal and show an error
        document.getElementById('question-modal').style.display = 'none';
        alert('Something went wrong when submitting your answer. Network error or server down. Please check your connection and try refreshing the page.');
        // Don't advance checkpoint -- let them retry
    });
});

/**
 * Handle Try Again button click.
 * This is the multi-stage feedback system -- after the first wrong answer,
 * the student gets a hint and a chance to retry the same question.
 */
document.getElementById('try-again-btn').addEventListener('click', () => {
    // Hide feedback modal
    document.getElementById('feedback-modal').style.display = 'none';

    // Show question modal again for retry
    document.getElementById('question-modal').style.display = 'block';

    // Clear the previous answer so they start fresh
    if (checkpoints[nextCheckpointIndex].question_type === 'short_answer') {
        document.getElementById('student-answer-text').value = '';
    } else {
        // Uncheck MCQ radio buttons
        const selected = document.querySelector('input[name="mcq-option"]:checked');
        if (selected) selected.checked = false;
    }
});

/**
 * Handle Continue button click.
 * Resume the video, advance to the next checkpoint, and update the timeline.
 */
document.getElementById('continue-btn').addEventListener('click', () => {
    // Guard against double-click -- if the modal is already hidden, don't do anything
    const feedbackModal = document.getElementById('feedback-modal');
    if (feedbackModal.style.display === 'none') return;

    // Hide the feedback modal
    feedbackModal.style.display = 'none';

    // Mark this checkpoint as completed in the timeline
    markCheckpointComplete(nextCheckpointIndex);

    // Advance to the next checkpoint
    // This is the key part of the linear search -- the cursor moves forward one step
    nextCheckpointIndex++;

    // If there are more checkpoints, resume the video
    if (nextCheckpointIndex < checkpoints.length) {
        player.playVideo();
    } else {
        // All checkpoints done -- session is complete
        // Call the /api/complete-session endpoint to calculate score and mark session complete
        fetch('/api/complete-session', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: SESSION_ID
            })
        })
        .then(response => response.json())
        .then(data => {
            // Redirect to the summary page
            window.location.href = `/summary/${data.session_id}`;
        })
        .catch(error => {
            console.error('Error completing session:', error);
            alert('Something went wrong when completing your session. Network error or server down. Your answers have been saved, but we cannot calculate the score right now. Please check your connection and try refreshing.');
        });
    }
});

/**
 * Build the checkpoint timeline UI.
 * One dot per checkpoint, initially empty (not completed).
 */
function buildCheckpointTimeline() {
    const timeline = document.getElementById('checkpoint-timeline');
    timeline.innerHTML = '';  // clear any existing dots

    checkpoints.forEach((checkpoint, index) => {
        const dot = document.createElement('div');
        dot.id = `checkpoint-dot-${index}`;
        dot.className = 'checkpoint-dot';
        dot.title = `${checkpoint.timestamp_seconds}s: ${checkpoint.question_text.substring(0, 30)}...`;

        timeline.appendChild(dot);
    });
}

/**
 * Mark a checkpoint as completed in the timeline.
 * Fill the dot to show progress.
 */
function markCheckpointComplete(index) {
    const dot = document.getElementById(`checkpoint-dot-${index}`);
    if (dot) {
        dot.classList.add('completed');
    }
}
