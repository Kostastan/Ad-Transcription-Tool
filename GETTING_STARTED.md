# 🎯 Getting Started Checklist

Use this checklist to set up and start using the Meta Ads Transcription Tool.

## ☐ Pre-Installation Checklist

### System Requirements
- [ ] Python 3.8+ installed (`python3 --version`)
- [ ] FFmpeg installed (`ffmpeg -version`)
- [ ] 4GB+ RAM available
- [ ] 2GB+ free disk space
- [ ] Internet connection working

### Knowledge Requirements
- [ ] Familiar with using terminal/command line
- [ ] Know how to navigate Meta Ads Library
- [ ] Know how to copy URLs from browser

---

## ☐ Installation Steps

### Option A: Automated Setup (Recommended)
- [ ] Navigate to project folder in terminal
- [ ] Run `chmod +x setup.sh`
- [ ] Run `./setup.sh`
- [ ] Wait for installation to complete
- [ ] Check for any error messages

### Option B: Manual Setup
- [ ] Create virtual environment (`python3 -m venv venv`)
- [ ] Activate environment (`source venv/bin/activate`)
- [ ] Install requirements (`pip install -r requirements.txt`)
- [ ] Install Playwright browsers (`playwright install chromium`)
- [ ] Create `.env` file (copy from README)

---

## ☐ Verification Steps

- [ ] Run test script (`python test_setup.py`)
- [ ] All tests show ✓ PASSED
- [ ] No critical errors displayed

### If tests fail:
- [ ] Check TROUBLESHOOTING.md for solutions
- [ ] Fix issues one by one
- [ ] Re-run test script until all pass

---

## ☐ First Run

- [ ] Activate virtual environment (`source venv/bin/activate`)
- [ ] Start application (`python app.py`)
- [ ] See "Running on http://0.0.0.0:5000" message
- [ ] No error messages in terminal

---

## ☐ Browser Access

- [ ] Open web browser
- [ ] Navigate to `http://localhost:5000`
- [ ] See Meta Ads Transcription Tool interface
- [ ] Input field is visible and clickable

---

## ☐ First Transcription Test

### Find a Test Ad
- [ ] Go to https://www.facebook.com/ads/library
- [ ] Search for a popular brand (e.g., "Nike", "Apple")
- [ ] Click on an ad that has a video (video icon visible)
- [ ] Copy the URL from browser address bar
- [ ] Verify URL contains "facebook.com/ads/library"

### Process the Ad
- [ ] Paste URL into tool input field
- [ ] Click "Transcribe Ad" button
- [ ] See loading spinner appear
- [ ] Wait patiently (1-3 minutes)
- [ ] No error messages appear

### Review Results
- [ ] Transcription section appears
- [ ] Transcription contains text (not just error message)
- [ ] Ad copy section appears
- [ ] Metadata sections show information
- [ ] Original link is clickable

### Test Copy Function
- [ ] Click "Copy" button on transcription
- [ ] See "Copied to clipboard!" toast message
- [ ] Open a text editor (Notes, Word, etc.)
- [ ] Paste (Cmd+V or Ctrl+V)
- [ ] Verify transcription text appears

---

## ☐ Understanding the Interface

### Input Section
- [ ] I know where to paste URLs
- [ ] I know what URLs to use (Meta Ads Library only)
- [ ] I see the help text with example URL format

### Loading State
- [ ] I understand processing takes 1-3 minutes
- [ ] I know not to close page during processing
- [ ] I see the loading spinner when processing

### Results Section
- [ ] I can read the transcription
- [ ] I can read the ad copy
- [ ] I can see metadata (run duration, platform, etc.)
- [ ] I can click copy buttons
- [ ] I can click original ad link

### Error Messages
- [ ] I know what to do if I see an error
- [ ] I checked TROUBLESHOOTING.md for solutions
- [ ] I understand some ads may not work (expired, image-only)

---

## ☐ Configuration (Optional)

- [ ] I know where the `.env` file is
- [ ] I understand what `WHISPER_MODEL` does
- [ ] I chose my preferred model size (tiny/base/small/medium/large)
- [ ] I know larger models = better accuracy but slower
- [ ] I know smaller models = faster but less accurate

### Model Selection Guide
Choose based on your needs:
- [ ] **tiny** - I need speed over accuracy
- [ ] **base** - I want balanced performance (recommended)
- [ ] **small** - I want better accuracy, can wait longer
- [ ] **medium** - I need high accuracy, have good hardware
- [ ] **large** - I need best accuracy, have powerful hardware

---

## ☐ Best Practices Understood

- [ ] I will process one ad at a time
- [ ] I will copy results before processing next ad
- [ ] I will not close page during processing
- [ ] I will verify URLs are from Meta Ads Library
- [ ] I will check if ads are still active
- [ ] I understand not all ads have videos
- [ ] I will use tool for research/analysis only
- [ ] I respect copyright and fair use principles

---

## ☐ Documentation Review

Quick reference - I know where to find:
- [ ] **README.md** - Complete guide and installation
- [ ] **QUICKSTART.md** - Fast setup instructions
- [ ] **USAGE_EXAMPLES.md** - How to use effectively
- [ ] **TESTING.md** - Testing procedures
- [ ] **TROUBLESHOOTING.md** - Problem solutions
- [ ] **PROJECT_SUMMARY.md** - Technical overview

---

## ☐ Troubleshooting Resources

I know what to do if:
- [ ] Transcription fails → Check TROUBLESHOOTING.md
- [ ] Scraping fails → Verify URL is valid and ad exists
- [ ] App won't start → Check dependencies and port availability
- [ ] Results are inaccurate → Try larger Whisper model
- [ ] Processing is slow → Use smaller model or wait for first-time setup
- [ ] "Module not found" → Activate virtual environment
- [ ] "ffmpeg not found" → Install ffmpeg
- [ ] Browser errors → Check static files loading

---

## ☐ Ready to Use!

### Final Checks
- [ ] App is running without errors
- [ ] I successfully transcribed at least one ad
- [ ] I can copy results to clipboard
- [ ] I know where documentation is
- [ ] I understand basic troubleshooting

### You're all set! 🎉

**To start using:**
1. Keep app running (`python app.py`)
2. Find ads on Meta Ads Library
3. Copy URLs
4. Paste into tool
5. Get transcriptions!

---

## 📚 Quick Reference Commands

```bash
# Activate environment
source venv/bin/activate

# Start app
python app.py

# Test setup
python test_setup.py

# Stop app
Ctrl+C in terminal
```

---

## 🆘 Need Help?

1. Check the error message
2. Look in TROUBLESHOOTING.md
3. Review relevant documentation file
4. Run test script to verify system
5. Check terminal logs for details

---

## ✅ Success Criteria

You know you're successful when:
- ✓ Can transcribe video ads consistently
- ✓ Results are accurate and useful
- ✓ Understand how to handle errors
- ✓ Can configure for your needs
- ✓ Know where to find help

**Congratulations! You're ready to analyze Meta ads! 🚀**

---

*Pro Tip: Bookmark this checklist for future reference or when helping others set up the tool.*

