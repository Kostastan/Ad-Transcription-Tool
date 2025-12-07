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
    
    // Clear previous results and errors
    hideError();
    hideResults();
    
    // Show loading state
    showLoading();
    disableButton();
    
    try {
        // Make API request
        const response = await fetch('/transcribe', {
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
        showError(error.message || 'An unexpected error occurred. Please try again.');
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

// Auto-focus input on page load
window.addEventListener('DOMContentLoaded', function() {
    document.getElementById('adUrl')?.focus();
});

