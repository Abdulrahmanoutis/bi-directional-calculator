/**
 * Intelligent Bidirectional Number-to-Words Calculator
 * JavaScript for real-time conversion and interactivity
 */

// DOM Elements
const userInput = document.getElementById('userInput');
const clearBtn = document.getElementById('clearBtn');
const inputType = document.getElementById('inputType');
const charCount = document.getElementById('charCount');
const conversionStatus = document.getElementById('conversionStatus');
const resultsSection = document.getElementById('resultsSection');
const numberResult = document.getElementById('numberResult');
const wordsResult = document.getElementById('wordsResult');
const currencyResult = document.getElementById('currencyResult');
const correctionsNotice = document.getElementById('correctionsNotice');
const correctionsList = document.getElementById('correctionsList');
const errorDisplay = document.getElementById('errorDisplay');
const errorMessage = document.getElementById('errorMessage');
const historyList = document.getElementById('historyList');
const clearHistoryBtn = document.getElementById('clearHistoryBtn');

// Debounce timer
let debounceTimer = null;
const DEBOUNCE_DELAY = 800; // milliseconds

/**
 * Initialize the application
 */
function init() {
    // Event listeners
    userInput.addEventListener('input', handleInput);
    clearBtn.addEventListener('click', clearInput);
    clearHistoryBtn.addEventListener('click', clearHistory);
    
    // Load history on page load
    loadHistory();
    
    console.log('✅ Calculator initialized');
}

/**
 * Handle input changes with debouncing
 */
function handleInput() {
    const value = userInput.value.trim();
    
    // Update character count
    charCount.textContent = `${userInput.value.length} characters`;
    
    // Show/hide clear button
    if (userInput.value.length > 0) {
        clearBtn.classList.add('visible');
    } else {
        clearBtn.classList.remove('visible');
