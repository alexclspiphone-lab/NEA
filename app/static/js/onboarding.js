/**
 * Onboarding modal for first-time visitors
 * Uses localStorage to track if they've seen the welcome message
 */

// Check if this is the user's first visit
// localStorage persists across sessions, so we only show this once
if (!localStorage.getItem('hasSeenOnboarding')) {
    showOnboardingModal();
}

function showOnboardingModal() {
    // Create the modal overlay and content dynamically
    // doing it in JS means we don't clutter the HTML templates
    const overlay = document.createElement('div');
    overlay.id = 'onboarding-modal';
    overlay.className = 'modal';
    overlay.style.display = 'block';

    overlay.innerHTML = `
        <div class="modal-content onboarding-content">
            <h2>Welcome to Active Revision!</h2>
            <p>Turn passive video watching into active learning in 3 simple steps:</p>

            <div class="onboarding-steps">
                <div class="onboarding-step">
                    <span class="step-number">1</span>
                    <div>
                        <strong>Add a Video</strong>
                        <p>Paste any YouTube link — a lecture, tutorial, or revision video.</p>
                    </div>
                </div>
                <div class="onboarding-step">
                    <span class="step-number">2</span>
                    <div>
                        <strong>Create Questions</strong>
                        <p>Set checkpoints at key moments with questions, hints, and worked examples.</p>
                    </div>
                </div>
                <div class="onboarding-step">
                    <span class="step-number">3</span>
                    <div>
                        <strong>Watch & Learn</strong>
                        <p>The video pauses automatically at each checkpoint. Answer questions to continue.</p>
                    </div>
                </div>
            </div>

            <p class="onboarding-why"><strong>Why this works:</strong> Active recall during video watching has been shown to significantly improve understanding and retention compared to passive watching.</p>

            <button id="onboarding-dismiss" class="btn">Get Started</button>
        </div>
    `;

    // Add it to the page
    document.body.appendChild(overlay);

    // Wire up the dismiss button
    document.getElementById('onboarding-dismiss').addEventListener('click', () => {
        overlay.style.display = 'none';
        overlay.remove();
        // Mark that they've seen it so it doesn't show again
        localStorage.setItem('hasSeenOnboarding', 'true');
    });
}
