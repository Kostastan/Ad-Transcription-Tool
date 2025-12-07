# Testing Guide & Edge Cases

## Meta Ads Transcription Tool - Testing Documentation

### Testing Checklist

This document outlines how to test the application and handles various edge cases.

## 1. Basic Functionality Tests

### Test 1: Valid Video Ad
**Input:** A Meta Ads Library URL with a video ad
**Expected Output:**
- ✓ Video transcription appears
- ✓ Ad copy is extracted
- ✓ Run duration is shown
- ✓ Platform information is displayed
- ✓ Page name is visible
- ✓ Original link works

**Test Steps:**
1. Go to https://www.facebook.com/ads/library
2. Find a video ad
3. Copy the URL
4. Paste into the tool
5. Click "Transcribe Ad"
6. Wait for processing
7. Verify all fields are populated

### Test 2: Image-Only Ad
**Input:** A Meta Ads Library URL with only images (no video)
**Expected Output:**
- ✓ Shows message: "[No video found in this ad]"
- ✓ Ad copy is still extracted
- ✓ Metadata is still shown

### Test 3: Carousel Ad
**Input:** A Meta Ads Library URL with multiple images/videos
**Expected Output:**
- ✓ Extracts first video if present
- ✓ Extracts combined ad copy
- ✓ Shows metadata correctly

## 2. Error Handling Tests

### Test 4: Invalid URL
**Input:** `https://example.com`
**Expected Output:**
- ✗ Error: "Invalid URL. Please provide a valid Meta Ads Library URL"

### Test 5: Empty Input
**Input:** (blank)
**Expected Output:**
- ✗ Error: "Please enter a Meta Ads Library URL"

### Test 6: Non-Existent Ad
**Input:** A Meta Ads Library URL with invalid ad ID
**Expected Output:**
- ✗ Error: "Failed to scrape ad data"

### Test 7: Deleted/Expired Ad
**Input:** URL to an ad that was removed
**Expected Output:**
- ✗ Error: "The ad might not exist or the page structure has changed"

## 3. Edge Cases

### Edge Case 1: Very Long Video (10+ minutes)
**Handling:**
- Transcription may take 10-15 minutes
- Loading indicator shows estimated time
- User can wait or refresh page
- Temporary files are cleaned up afterward

### Edge Case 2: Non-English Audio
**Handling:**
- Whisper can auto-detect language
- Transcription works for 90+ languages
- May be less accurate for non-English content

### Edge Case 3: Music/No Speech
**Handling:**
- Whisper attempts transcription
- May return empty or nonsensical text
- User can see that video had no speech

### Edge Case 4: Poor Audio Quality
**Handling:**
- Transcription may have errors
- Whisper does its best with noisy audio
- Results may be incomplete

### Edge Case 5: Protected/Private Content
**Handling:**
- Playwright may not be able to access
- Error message displayed to user
- No crash or hang

### Edge Case 6: Rate Limiting
**Handling:**
- Meta may rate limit requests
- Scraper will timeout after 60 seconds
- User receives clear error message

### Edge Case 7: Large Video File (500MB+)
**Handling:**
- Download may take time
- 5-minute timeout on download
- Files cleaned up to prevent disk space issues

### Edge Case 8: Multiple Simultaneous Requests
**Handling:**
- Flask handles concurrent requests
- Each request uses isolated temp files
- No interference between requests

## 4. Performance Tests

### Test 8: Small Video (30 seconds)
**Expected Time:**
- Tiny model: 30-60 seconds
- Base model: 1-2 minutes
- Small model: 2-3 minutes

### Test 9: Medium Video (2 minutes)
**Expected Time:**
- Tiny model: 1-2 minutes
- Base model: 2-4 minutes
- Small model: 4-6 minutes

### Test 10: Large Video (5+ minutes)
**Expected Time:**
- Tiny model: 3-5 minutes
- Base model: 5-10 minutes
- Small model: 10-15 minutes

## 5. UI/UX Tests

### Test 11: Copy to Clipboard
**Test Steps:**
1. Complete a transcription
2. Click "Copy" button on transcription
3. Paste into another app
4. Verify text matches

**Expected:** Toast notification "Copied to clipboard! ✓"

### Test 12: Responsive Design
**Test Steps:**
1. Open app on mobile device or resize browser
2. Verify layout adapts
3. All buttons are clickable
4. Text is readable

### Test 13: Multiple Requests
**Test Steps:**
1. Submit a URL
2. Wait for loading state
3. Submit another URL (should disable button)
4. Verify only one request processes

## 6. System Tests

### Test 14: Missing Dependencies
**Scenarios:**
- ffmpeg not installed → Clear error message
- Playwright browser not installed → Clear error message
- Python package missing → Import error with helpful message

### Test 15: Disk Space
**Scenarios:**
- Low disk space during download → Error message
- Automatic cleanup of temp files → Downloads folder stays small

### Test 16: Network Issues
**Scenarios:**
- Slow internet → Extended download time
- Connection drops → Timeout error
- Invalid video URL → Download failure

## 7. Known Limitations

### Current Limitations:
1. **Language Detection**: Best for English, good for major languages
2. **Video Quality**: Requires accessible video URL in page source
3. **Page Structure**: May break if Meta changes their layout
4. **Rate Limits**: No built-in retry mechanism
5. **Concurrent Users**: Limited by server resources
6. **Video Length**: Very long videos (30+ min) may timeout

### Not Supported:
- ✗ Stories ads (different format)
- ✗ Live video ads
- ✗ Interactive ads
- ✗ Playable ads
- ✗ Bulk processing multiple URLs
- ✗ Scheduled/automated scraping

## 8. Manual Test Script

```bash
# Run the test setup to verify system
python test_setup.py

# Start the application
python app.py

# Open browser
open http://localhost:5000

# Test Cases (use real URLs from Meta Ads Library):
# 1. Video ad with speech
# 2. Image-only ad
# 3. Invalid URL
# 4. Empty input
```

## 9. Automated Tests (Future)

For production deployment, consider adding:
- Unit tests for scraper module
- Unit tests for transcriber module
- Integration tests for API endpoints
- Mock tests for Playwright interactions
- End-to-end tests with test fixtures

## 10. Monitoring & Logging

The application logs:
- Request URLs
- Scraping progress
- Transcription status
- Errors and exceptions

Check logs for debugging:
```bash
# View real-time logs
python app.py

# Logs show in terminal output
```

## Success Criteria

The application is working correctly if:
- ✓ Valid video ads are transcribed successfully
- ✓ Ad copy is extracted accurately
- ✓ Metadata is displayed correctly
- ✓ Error messages are clear and helpful
- ✓ UI is responsive and user-friendly
- ✓ Temporary files are cleaned up
- ✓ No crashes or hangs

## Troubleshooting

### If transcription fails:
1. Check if video URL was found in scraper output
2. Verify ffmpeg is installed
3. Check if Whisper model is downloaded
4. Look at server logs for errors

### If scraping fails:
1. Verify URL is valid and ad exists
2. Check if Playwright browser is installed
3. Meta may have changed page structure
4. Try with headless=False to see browser

### If UI issues:
1. Clear browser cache
2. Check browser console for errors
3. Verify static files are loading
4. Check network tab for API errors

---

**Note:** Meta's Ads Library structure may change over time. The scraper uses multiple fallback methods but may require updates if Meta significantly redesigns their pages.

