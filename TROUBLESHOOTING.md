# Troubleshooting Guide

## Common Issues and Solutions

### Installation Issues

#### Issue: "Python version not found" or "python3: command not found"

**Solution:**
```bash
# Check if Python is installed
python --version
python3 --version

# If not installed:
# macOS: brew install python3
# Ubuntu: sudo apt install python3
# Windows: Download from python.org
```

#### Issue: "ffmpeg: command not found"

**Solution:**
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt update
sudo apt install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
# Add to PATH environment variable
```

#### Issue: "playwright install chromium failed"

**Solution:**
```bash
# Make sure you're in virtual environment
source venv/bin/activate

# Try installing with specific platform
playwright install chromium --with-deps

# If still fails, check system requirements
python -m playwright install-deps
```

#### Issue: "pip install failed" or "Could not install requirements"

**Solution:**
```bash
# Update pip first
pip install --upgrade pip

# Install one by one to identify problematic package
pip install flask
pip install playwright
pip install openai-whisper
pip install yt-dlp
pip install requests
pip install python-dotenv

# If whisper fails, try:
pip install git+https://github.com/openai/whisper.git
```

### Runtime Issues

#### Issue: "Module not found" when running app.py

**Solution:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Verify packages are installed
pip list

# Reinstall if needed
pip install -r requirements.txt
```

#### Issue: "Address already in use" or "Port 5000 is busy"

**Solution:**
```bash
# Option 1: Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Option 2: Change port in .env file
echo "PORT=5001" >> .env

# Then restart app
python app.py
```

#### Issue: Flask app starts but page doesn't load

**Solution:**
1. Check if server is running: http://localhost:5000/health
2. Check firewall settings
3. Try with explicit host:
   ```bash
   flask run --host=0.0.0.0 --port=5000
   ```

### Scraping Issues

#### Issue: "Failed to scrape ad data"

**Possible Causes & Solutions:**

1. **Invalid URL**
   - Verify URL is from facebook.com/ads/library
   - Check that ad ID exists and ad is still active

2. **Ad was removed**
   - The ad may have been deleted or expired
   - Try with a different, active ad

3. **Rate limiting**
   - Meta may be rate limiting your requests
   - Wait a few minutes and try again
   - Consider using VPN if repeatedly blocked

4. **Page structure changed**
   - Meta may have updated their page layout
   - Check scraper.py and update selectors if needed

**Debug Mode:**
```python
# In scraper.py, change to headless=False to see browser
scraper = MetaAdsScraper(headless=False)
```

#### Issue: "No video found in this ad"

**Possible Causes:**
1. Ad is image-only (no video)
2. Video is behind authentication/login
3. Video URL not in accessible location
4. Video is in a carousel (only first one extracted)

**This is expected** for image-only ads. The tool will still extract ad copy and metadata.

### Transcription Issues

#### Issue: "Failed to download video"

**Solution:**
```bash
# Test video download manually
yt-dlp "VIDEO_URL_HERE"

# If yt-dlp fails, check:
# 1. URL is accessible
# 2. Video is not geo-restricted
# 3. Network connection is stable

# Update yt-dlp
pip install --upgrade yt-dlp
```

#### Issue: "Audio extraction failed"

**Solution:**
```bash
# Test ffmpeg manually
ffmpeg -i input_video.mp4 -vn -acodec pcm_s16le output.wav

# If fails, reinstall ffmpeg
# macOS: brew reinstall ffmpeg
# Ubuntu: sudo apt reinstall ffmpeg

# Check ffmpeg is in PATH
which ffmpeg
```

#### Issue: "Whisper transcription failed" or "Out of memory"

**Solutions:**

1. **Use smaller model:**
   ```bash
   # Edit .env file
   WHISPER_MODEL=tiny  # or base instead of small/medium/large
   ```

2. **Close other applications** to free up RAM

3. **For very large videos**, split them first or use cloud instance

4. **Check Whisper installation:**
   ```bash
   pip uninstall openai-whisper
   pip install openai-whisper
   ```

#### Issue: Transcription is gibberish or inaccurate

**Solutions:**

1. **Audio quality is poor** - Whisper does its best but can't fix bad audio
2. **Heavy background music** - May interfere with speech recognition
3. **Strong accents** - Try larger model (small, medium, large)
4. **Non-English** - Whisper auto-detects but English is most accurate

**Try larger model:**
```bash
# In .env
WHISPER_MODEL=small  # or medium for better accuracy
```

#### Issue: First transcription is very slow

**Explanation:** Whisper downloads the model file on first use:
- tiny: ~39 MB
- base: ~74 MB
- small: ~244 MB
- medium: ~769 MB
- large: ~1550 MB

**Solution:** This is normal. Subsequent transcriptions will be much faster as model is cached.

### UI/Frontend Issues

#### Issue: "Cannot read property of null" in browser console

**Solution:**
1. Hard refresh browser: Cmd+Shift+R (Mac) or Ctrl+Shift+R (Windows)
2. Clear browser cache
3. Check if static files are loading: http://localhost:5000/static/script.js

#### Issue: Copy to clipboard doesn't work

**Solution:**
1. **Browser permissions**: Some browsers block clipboard access
2. **Use HTTPS**: Clipboard API requires secure context
3. **Fallback method**: Select text and Cmd+C/Ctrl+C manually

#### Issue: Loading spinner stuck/infinite

**Solution:**
1. Check browser console for errors
2. Check server logs for backend errors
3. Refresh page and try again
4. Video may be too large or download timed out

### Performance Issues

#### Issue: Application is very slow

**Optimization tips:**

1. **Use faster Whisper model:**
   ```bash
   WHISPER_MODEL=tiny  # Fastest
   ```

2. **Close unused applications** to free resources

3. **Check system resources:**
   ```bash
   # Check CPU and memory
   top  # or htop on Linux
   ```

4. **For production**, consider:
   - Using GPU-accelerated Whisper
   - Async processing with Celery
   - Caching results
   - Rate limiting

#### Issue: Downloads folder filling up disk space

**Solution:**
```bash
# Manual cleanup
rm -rf downloads/*

# The app should auto-cleanup, but if not, add cron job:
# Clean files older than 1 day
find downloads/ -type f -mtime +1 -delete
```

### Network Issues

#### Issue: "Connection timeout" or "Network error"

**Solution:**
1. Check internet connection
2. Check if facebook.com is accessible
3. Try with VPN if behind firewall
4. Increase timeout in scraper.py:
   ```python
   page.goto(url, wait_until='networkidle', timeout=120000)  # 2 minutes
   ```

#### Issue: "SSL certificate verification failed"

**Solution:**
```bash
# Update certificates
pip install --upgrade certifi

# Or temporarily disable verification (not recommended for production)
# In transcriber.py, add verify=False to requests.get()
```

### System-Specific Issues

#### macOS: "Operation not permitted"

**Solution:**
```bash
# Grant Terminal full disk access
# System Preferences > Security & Privacy > Privacy > Full Disk Access
# Add Terminal.app
```

#### Linux: "Permission denied" errors

**Solution:**
```bash
# Fix permissions on project folder
chmod -R 755 .

# Make scripts executable
chmod +x setup.sh
```

#### Windows: Scripts won't run

**Solution:**
1. Use Windows Subsystem for Linux (WSL) if possible
2. Or adapt scripts for PowerShell
3. Or use Python directly without shell scripts

### Still Having Issues?

**Debug Checklist:**

1. ✓ Python 3.8+ installed
2. ✓ Virtual environment activated
3. ✓ All requirements installed
4. ✓ ffmpeg installed and in PATH
5. ✓ Playwright browsers installed
6. ✓ Port 5000 not in use
7. ✓ Internet connection working
8. ✓ No firewall blocking
9. ✓ Enough disk space (2GB+ free)
10. ✓ Enough RAM (4GB+ recommended)

**Get verbose logs:**
```bash
# Run with debug logging
FLASK_DEBUG=True python app.py

# Check Python path
which python
python --version

# Check installed packages
pip list

# Test individual components
python scraper.py "URL_HERE"
python transcriber.py "VIDEO_URL_HERE"
python test_setup.py
```

**Common command sequence to reset:**
```bash
# Start fresh
deactivate  # if in venv
rm -rf venv/
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
python test_setup.py
python app.py
```

---

If none of these solutions work, please:
1. Check the GitHub issues (if hosted on GitHub)
2. Run `python test_setup.py` and share output
3. Share error logs from terminal
4. Provide system info (OS, Python version, etc.)

