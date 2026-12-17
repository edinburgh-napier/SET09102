let currentChallengeData = null;

/**
 * Build the request URL from the configuration. The only parameter sent is
 * the difficulty level; the server script holds any credentials it needs.
 */
function buildChallengeUrl(level) {
    const cfg = window.APP_CONFIG;
    const params = new URLSearchParams();
    params.set(cfg.difficulty.param, String(level));
    return `${cfg.generatorUrl}?${params.toString()}`;
}

/**
 * Return the difficulty as an integer within the configured range, or null
 * if the value is not valid.
 */
function parseDifficulty(value) {
    const range = window.APP_CONFIG.difficulty;
    const level = Number.parseInt(value, 10);
    if (!Number.isInteger(level) || level < range.min || level > range.max) {
        return null;
    }
    return level;
}

async function fetchChallenge() {
    if (!window.APP_CONFIG) {
        alert("The exercise is not configured (js/config.js did not load).");
        return;
    }

    const level = parseDifficulty(document.getElementById('difficulty-select').value);
    if (level === null) {
        alert("Please choose a difficulty level.");
        return;
    }
    const url = buildChallengeUrl(level);

    // Show loading spinner
    const loadingOverlay = document.getElementById('loading-overlay');
    loadingOverlay.classList.add('active');

    // Give up if the server does not answer in time, so the spinner cannot hang
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), window.APP_CONFIG.timeoutMs);

    try {
        const response = await fetch(url, { signal: controller.signal });

        if (!response.ok) {
            const json = await response.json().catch(() => ({}));
            alert(`Server error: ${json.error || response.status}`);
            return;
        }

        const json = await response.json();

        if (json.success) {
            currentChallengeData = json.data;
            renderUI();
        } else {
            alert(`Failed to generate challenge: ${json.error || 'Unknown error'}`);
        }
    } catch (e) {
        if (e.name === 'AbortError') {
            alert("The server took too long to respond. Please try again.");
        } else {
            console.error('Fetch error:', e);
            alert(`Error fetching challenge: ${e.message}\nCheck browser console for details.`);
        }
    } finally {
        clearTimeout(timer);
        // Hide loading spinner
        loadingOverlay.classList.remove('active');
    }
}

function checkAnswers() {
    // 1. Collect selected checkboxes
    const selected = Array.from(document.querySelectorAll('input[name="problem"]:checked'))
                          .map(el => el.value);

    const correct = currentChallengeData.metadata.problems_included;

    // 2. Logic for messages (as per your requirements)
    const matches = selected.filter(p => correct.includes(p)).length;
    const score = (matches / correct.length) * 100;

    let feedback = "";
    if (score === 100) {
        feedback = "Congratulations! Perfect identification.";
    } else if (score > 0) {
        feedback = "Good start! You identified some issues. Keep refining.";
    } else {
        const suggestion = document.getElementById('difficulty-select').value > 1
            ? "Try dropping down a difficulty level."
            : "Try more familiarization exercises first.";
        feedback = `Not quite. ${suggestion}`;
    }

    // 3. Show Code & Results
    document.getElementById('fixed-code-area').innerText = currentChallengeData.fixed_code;
    // Build the feedback with text nodes so server-supplied text is never parsed as HTML
    const feedbackEl = document.getElementById('feedback-msg');
    feedbackEl.textContent = "";
    const bold = document.createElement('b');
    bold.textContent = feedback;
    feedbackEl.appendChild(bold);
    feedbackEl.appendChild(document.createElement('br'));
    feedbackEl.appendChild(document.createTextNode(currentChallengeData.explanation));
    document.getElementById('result-section').style.display = "block";

    // 4. Hide options and submit button after submission
    document.getElementById('options-container').style.display = "none";
    document.getElementById('submit-btn').style.display = "none";

    // 5. Report to Moodle
    ScormProcess.setScore(score);
}

function renderUI() {
    // Show the problem code
    document.getElementById('problem-code').innerText = currentChallengeData.code_with_problem;

    // All possible problem types from the API
    const allProblems = [
        "single_responsibility",
        "open_closed",
        "liskov_substitution",
        "interface_segregation",
        "dependency_inversion",
        "yagni",
        "kiss",
        "dry",
        "law_of_demeter",
        "god_class",
        "long_method",
        "magic_numbers",
        "poor_naming",
        "primitive_obsession",
        "feature_envy"
    ];

    const container = document.getElementById('options-container');
    container.innerHTML = ""; // Clear old ones

    allProblems.forEach(prob => {
        const displayName = prob.replace(/_/g, ' ')
            .split(' ')
            .map(word => word.charAt(0).toUpperCase() + word.slice(1))
            .join(' ');

        container.innerHTML += `
            <label style="display:block; margin-bottom: 5px;">
                <input type="checkbox" name="problem" value="${prob}"> ${displayName}
            </label>`;
    });

    // Show options and submit button for new challenge
    document.getElementById('options-container').style.display = "block";
    document.getElementById('submit-btn').style.display = "block";
    document.getElementById('result-section').style.display = "none";
}
