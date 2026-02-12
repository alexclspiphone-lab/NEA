// player.js -- YouTube player + checkpoint synchronisation
// This is the core of the active engagement mechanism.
// The checkpoint algorithm from Design 2.3 lives here.

var player;
var checkpoints = [];
var nextCheckpointIndex = 0;
var pollingInterval = null;
var questionsAnswered = 0;

// ---- Load checkpoint data from Flask ----
// All checkpoint data gets pre-loaded when the page starts,
// so questions appear instantly when a checkpoint is reached.
// This is the pre-loading approach from Design 2.1.

function loadCheckpoints() {
    fetch(API_CHECKPOINTS_URL)
        .then(function(response) { return response.json(); })
        .then(function(data) {
            checkpoints = data;
            buildTimeline();
            loadYouTubeAPI();
        });
}

// ---- YouTube IFrame API ----

function loadYouTubeAPI() {
    var tag = document.createElement('script');
    tag.src = "https://www.youtube.com/iframe_api";
    var firstScriptTag = document.getElementsByTagName('script')[0];
    firstScriptTag.parentNode.insertBefore(tag, firstScriptTag);
}

// This function name is required by the YouTube API -- it gets
// called automatically when the API script finishes loading
function onYouTubeIframeAPIReady() {
    player = new YT.Player('player', {
        height: '480',
        width: '854',
        videoId: VIDEO_ID,
        playerVars: {
            'playsinline': 1,
            'rel': 0
        },
        events: {
            'onReady': onPlayerReady,
            'onStateChange': onPlayerStateChange
        }
    });
}

function onPlayerReady(event) {
    // Don't auto-play -- let the student click play when ready
}

function onPlayerStateChange(event) {
    // YT.PlayerState.PLAYING === 1
    if (event.data === 1) {
        // Start the polling loop when the video plays
        startPolling();
    } else {
        // Stop polling when paused/ended to save resources
        stopPolling();
    }
}

// ---- Checkpoint Polling Loop ----
// This is the checkpoint synchronisation algorithm from Design 2.3.
// Every 500ms, check if the video has reached the next checkpoint.

function startPolling() {
    if (pollingInterval) return; // already running
    pollingInterval = setInterval(checkForCheckpoint, 500);
}

function stopPolling() {
    if (pollingInterval) {
        clearInterval(pollingInterval);
        pollingInterval = null;
    }
}

function checkForCheckpoint() {
    // If all checkpoints have been done, stop checking
    if (nextCheckpointIndex >= checkpoints.length) {
        stopPolling();
        return;
    }

    var currentTime = player.getCurrentTime();
    var nextCheckpoint = checkpoints[nextCheckpointIndex];

    // Using >= instead of == because the timer fires every 500ms,
    // so the exact timestamp might be missed. This catches it on the
    // next tick after the video passes that point. (Design 2.3)
    if (currentTime >= nextCheckpoint.timestamp_seconds) {
        player.pauseVideo();
        showQuestion(nextCheckpoint);
        nextCheckpointIndex++;
    }
}

// ---- Question Display ----

function showQuestion(checkpoint) {
    var overlay = document.getElementById('question-overlay');
    var questionPanel = document.getElementById('question-panel');
    var feedbackPanel = document.getElementById('feedback-panel');

    // Show question, hide feedback
    questionPanel.style.display = 'block';
    feedbackPanel.style.display = 'none';

    // Set question text
    document.getElementById('question-text').textContent = checkpoint.question_text;

    // Show the right input type
    var shortAnswerDiv = document.getElementById('short-answer-input');
    var mcqDiv = document.getElementById('mcq-input');

    if (checkpoint.question_type === 'mcq') {
        shortAnswerDiv.style.display = 'none';
        mcqDiv.style.display = 'block';

        // Build MCQ radio buttons
        mcqDiv.innerHTML = '';
        checkpoint.options.forEach(function(option) {
            var label = document.createElement('label');
            label.className = 'mcq-option';
            var radio = document.createElement('input');
            radio.type = 'radio';
            radio.name = 'mcq-answer';
            radio.value = option;
            label.appendChild(radio);
            label.appendChild(document.createTextNode(' ' + option));
            mcqDiv.appendChild(label);
        });
    } else {
        shortAnswerDiv.style.display = 'block';
        mcqDiv.style.display = 'none';
        document.getElementById('answer-input').value = '';
        document.getElementById('answer-input').focus();
    }

    // Store the current checkpoint for the submit handler
    overlay.dataset.questionId = checkpoint.question_id;
    overlay.dataset.questionType = checkpoint.question_type;

    // Show the overlay
    overlay.style.display = 'flex';
}

// ---- Answer Submission (AJAX) ----

document.getElementById('submit-answer-btn').addEventListener('click', function() {
    var overlay = document.getElementById('question-overlay');
    var questionType = overlay.dataset.questionType;
    var questionId = parseInt(overlay.dataset.questionId);
    var studentAnswer;

    if (questionType === 'mcq') {
        var selected = document.querySelector('input[name="mcq-answer"]:checked');
        if (!selected) {
            alert('Please select an answer.');
            return;
        }
        studentAnswer = selected.value;
    } else {
        studentAnswer = document.getElementById('answer-input').value.trim();
        if (!studentAnswer) {
            alert('Please type an answer.');
            return;
        }
    }

    // Send to Flask via AJAX -- no page reload!
    // This is critical because reloading would destroy the YouTube player
    fetch(API_SUBMIT_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            session_id: SESSION_ID,
            question_id: questionId,
            student_answer: studentAnswer
        })
    })
    .then(function(response) { return response.json(); })
    .then(function(data) {
        showFeedback(data, studentAnswer);
    });
});

// ---- Feedback Display ----

function showFeedback(data, studentAnswer) {
    var questionPanel = document.getElementById('question-panel');
    var feedbackPanel = document.getElementById('feedback-panel');

    questionPanel.style.display = 'none';
    feedbackPanel.style.display = 'block';

    var indicator = document.getElementById('feedback-indicator');
    var yourAnswer = document.getElementById('feedback-your-answer');
    var correctAnswer = document.getElementById('feedback-correct-answer');
    var feedbackText = document.getElementById('feedback-text');

    if (data.is_correct) {
        indicator.textContent = 'Correct!';
        indicator.className = 'feedback-correct';
        yourAnswer.textContent = 'Your answer: "' + studentAnswer + '"';
        correctAnswer.style.display = 'none';
        feedbackText.textContent = '';
    } else {
        indicator.textContent = 'Not quite.';
        indicator.className = 'feedback-incorrect';
        yourAnswer.textContent = 'Your answer: "' + studentAnswer + '"';
        correctAnswer.textContent = 'Correct answer: "' + data.correct_answer + '"';
        correctAnswer.style.display = 'block';
        feedbackText.textContent = data.feedback;
    }

    // Update the counter
    questionsAnswered++;
    document.getElementById('questions-answered').textContent = questionsAnswered;

    // Update the timeline
    updateTimeline(nextCheckpointIndex - 1);
}

// ---- Continue Button ----

document.getElementById('continue-btn').addEventListener('click', function() {
    var overlay = document.getElementById('question-overlay');
    overlay.style.display = 'none';

    // Check if there are more checkpoints
    if (nextCheckpointIndex >= checkpoints.length) {
        // Session complete -- tell Flask and redirect to summary
        completeSession();
    } else {
        // Resume the video
        player.playVideo();
    }
});

// ---- Session Completion ----

function completeSession() {
    fetch(API_COMPLETE_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            session_id: SESSION_ID
        })
    })
    .then(function(response) { return response.json(); })
    .then(function(data) {
        // Redirect to the summary page
        window.location.href = SUMMARY_URL;
    });
}

// ---- Checkpoint Timeline ----
// Visual indicator showing which checkpoints have been completed

function buildTimeline() {
    var timeline = document.getElementById('checkpoint-timeline');
    timeline.innerHTML = '';

    checkpoints.forEach(function(cp, index) {
        var dot = document.createElement('div');
        dot.className = 'timeline-dot pending';
        dot.title = formatTime(cp.timestamp_seconds);

        var label = document.createElement('span');
        label.className = 'timeline-label';
        label.textContent = formatTime(cp.timestamp_seconds);

        var item = document.createElement('div');
        item.className = 'timeline-item';
        item.appendChild(dot);
        item.appendChild(label);
        timeline.appendChild(item);
    });
}

function updateTimeline(completedIndex) {
    var dots = document.querySelectorAll('.timeline-dot');
    if (dots[completedIndex]) {
        dots[completedIndex].className = 'timeline-dot completed';
    }
}

function formatTime(seconds) {
    var mins = Math.floor(seconds / 60);
    var secs = seconds % 60;
    return mins + ':' + (secs < 10 ? '0' : '') + secs;
}

// Allow submitting with Enter key on short answer
document.getElementById('answer-input').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        document.getElementById('submit-answer-btn').click();
    }
});

// ---- Start everything ----
loadCheckpoints();
