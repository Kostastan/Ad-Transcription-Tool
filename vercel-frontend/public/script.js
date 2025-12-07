// Configuration
let API_BASE_URL = localStorage.getItem('apiBaseUrl') || 'http://localhost:5000';

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    // Load saved API URL
    const savedUrl = localStorage.getItem('apiBaseUrl');
    if (savedUrl) {
        document.getElementById('apiUrl').value = savedUrl;
        API_BASE_URL = savedUrl;
        hideConfigSection();
    } else {
        showConfigSection();
    }
    
    // Auto-focus appropriate input
    if (document.getElementById('apiConfig').classList.contains('hidden')) {
        document.getElementById('adUrl')?.focus();
    } else {
        document.getElementById('apiUrl')?.focus();
    }
});

// Save API URL configuration
function saveApiUrl() {
    const apiUrlInput = document.getElementById('apiUrl');
    const url = apiUrlInput.value.trim();
    
    if (!url) {
        showError('Please enter a valid API URL');
        return;
    }
    
    // Remove trailing slash
    const cleanUrl = url.replace(/\/$/, '');
    
    // Test the API connection
    testApiConnection(cleanUrl).then(isValid => {
        if (isValid) {
            localStorage.setItem('apiBaseUrl', cleanUrl);
            API_BASE_URL = cleanUrl;
            hideConfigSection();
            showToast('API URL saved successfully! ✓');
            document.getElementById('adUrl')?.focus();
        } else {
            showError('Could not connect to API. Please check the URL and make sure the backend is running.');
        }
    });
}

// Test API connection
async function testApiConnection(url) {
    try {
        const response = await fetch(`${url}/health`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            },
        });
        return response.ok;
    } catch (error) {
        console.error('API connection test failed:', error);
        return false;
    }
}

// Show/hide config section
function showConfigSection() {
    document.getElementById('apiConfig').classList.remove('hidden');
}

function hideConfigSection() {
    document.getElementById('apiConfig').classList.add('hidden');
}

// Main transcription function
async function transcribeAd() {
    const urlInput = document.getElementById('adUrl');
    const url = urlInput.value.trim();
    
    // Validate input
    if (!url) {
        showError('Please enter a Meta Ads Library URL');
        return;
    }
    
    if (!url.includes('facebook.com/ads/library')) {
        showError('Please enter a valid Meta Ads Library URL (should contain "facebook.com/ads/library")');
        return;
    }
    
    // Check if API is configured
    if (!API_BASE_URL) {
        showError('Please configure your backend API URL first');
        showConfigSection();
        return;
    }
    
    // Clear previous results and errors
    hideError();
    hideResults();
    
    // Show loading state
    showLoading();
    disableButton();
    
    try {
        // Make API request
        const response = await fetch(`${API_BASE_URL}/transcribe`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ url: url })
        });
        
        const data = await response.json();
        
        if (!response.ok || !data.success) {
            throw new Error(data.error || 'Failed to transcribe ad');
        }
        
        // Display results
        displayResults(data.data);
        
    } catch (error) {
        console.error('Error:', error);
        
        // Check if it's a connection error
        if (error.message.includes('fetch') || error.message === 'Failed to fetch') {
            showError('Could not connect to backend API. Please check:\n1. Backend is running\n2. API URL is correct\n3. CORS is enabled on backend');
            showConfigSection();
        } else {
            showError(error.message || 'An unexpected error occurred. Please try again.');
        }
    } finally {
        hideLoading();
        enableButton();
    }
}

// Display results in the UI
function displayResults(data) {
    // Set transcription
    document.getElementById('transcription').textContent = data.transcription || 'No transcription available';
    
    // Set ad copy
    document.getElementById('adCopy').textContent = data.ad_copy || 'No ad copy found';
    
    // Set metadata
    document.getElementById('runDuration').textContent = data.run_duration || 'Unknown';
    document.getElementById('platform').textContent = data.platform || 'Unknown';
    document.getElementById('pageName').textContent = data.page_name || 'Unknown';
    
    // Set ad link
    const adLink = document.getElementById('adLink');
    adLink.href = data.ad_url;
    adLink.textContent = data.ad_url;
    
    // Show results section
    showResults();
    
    // Scroll to results
    document.getElementById('resultsSection').scrollIntoView({ 
        behavior: 'smooth', 
        block: 'start' 
    });
}

// Copy text to clipboard
async function copyToClipboard(elementId) {
    const element = document.getElementById(elementId);
    const text = element.textContent;
    
    try {
        await navigator.clipboard.writeText(text);
        showToast('Copied to clipboard! ✓');
    } catch (error) {
        console.error('Failed to copy:', error);
        // Fallback for older browsers
        fallbackCopy(text);
    }
}

// Fallback copy method for older browsers
function fallbackCopy(text) {
    const textarea = document.createElement('textarea');
    textarea.value = text;
    textarea.style.position = 'fixed';
    textarea.style.opacity = '0';
    document.body.appendChild(textarea);
    textarea.select();
    
    try {
        document.execCommand('copy');
        showToast('Copied to clipboard! ✓');
    } catch (error) {
        showToast('Failed to copy');
    } finally {
        document.body.removeChild(textarea);
    }
}

// Show toast notification
function showToast(message) {
    // Remove existing toast if any
    const existingToast = document.querySelector('.toast');
    if (existingToast) {
        existingToast.remove();
    }
    
    const toast = document.createElement('div');
    toast.className = 'toast';
    toast.textContent = message;
    document.body.appendChild(toast);
    
    // Auto-remove after 3 seconds
    setTimeout(() => {
        toast.remove();
    }, 3000);
}

// UI state management functions
function showLoading() {
    document.getElementById('loadingState').classList.remove('hidden');
}

function hideLoading() {
    document.getElementById('loadingState').classList.add('hidden');
}

function showResults() {
    document.getElementById('resultsSection').classList.remove('hidden');
}

function hideResults() {
    document.getElementById('resultsSection').classList.add('hidden');
}

function showError(message) {
    const errorDiv = document.getElementById('errorMessage');
    errorDiv.textContent = message;
    errorDiv.classList.remove('hidden');
}

function hideError() {
    document.getElementById('errorMessage').classList.add('hidden');
}

function disableButton() {
    const btn = document.getElementById('transcribeBtn');
    btn.disabled = true;
    document.getElementById('btnText').classList.add('hidden');
    document.getElementById('btnLoader').classList.remove('hidden');
}

function enableButton() {
    const btn = document.getElementById('transcribeBtn');
    btn.disabled = false;
    document.getElementById('btnText').classList.remove('hidden');
    document.getElementById('btnLoader').classList.add('hidden');
}

// Allow Enter key to submit
document.getElementById('adUrl')?.addEventListener('keypress', function(event) {
    if (event.key === 'Enter') {
        transcribeAd();
    }
});

document.getElementById('apiUrl')?.addEventListener('keypress', function(event) {
    if (event.key === 'Enter') {
        saveApiUrl();
    }
});

// Add settings button to toggle config
function toggleConfig() {
    const configSection = document.getElementById('apiConfig');
    if (configSection.classList.contains('hidden')) {
        showConfigSection();
    } else {
        hideConfigSection();
    }
}

// Add keyboard shortcut for settings (Cmd/Ctrl + ,)
document.addEventListener('keydown', function(event) {
    if ((event.metaKey || event.ctrlKey) && event.key === ',') {
        event.preventDefault();
        toggleConfig();
    }
});

