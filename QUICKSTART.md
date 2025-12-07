# Quick Start Guide

## Meta Ads Transcription Tool

Welcome! This guide will get you up and running in 5 minutes.

### Prerequisites Check

Before starting, make sure you have:
- [ ] Python 3.8 or higher installed
- [ ] FFmpeg installed (required for audio processing)

### Installation (Option 1: Automated)

Run the setup script:

```bash
chmod +x setup.sh
./setup.sh
```

This will:
- Create a virtual environment
- Install all dependencies
- Install Playwright browsers
- Configure the environment

### Installation (Option 2: Manual)

1. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers:**
   ```bash
   playwright install chromium
   ```

4. **Copy environment file:**
   ```bash
   cp .env.example .env
   ```

### Verify Installation

Run the test script to verify everything is working:

```bash
python test_setup.py
```

### Start the Application

1. **Activate virtual environment** (if not already activated):
   ```bash
   source venv/bin/activate
   ```

2. **Run the app:**
   ```bash
   python app.py
   ```

3. **Open your browser:**
   - Navigate to: http://localhost:5000

### How to Use

1. Go to [Meta Ads Library](https://www.facebook.com/ads/library)
2. Find an ad you want to transcribe
3. Copy the URL (should look like: `https://www.facebook.com/ads/library/?id=XXXXX`)
4. Paste it into the input field in the tool
5. Click "Transcribe Ad"
6. Wait 1-3 minutes for processing
7. View and copy the results!

### What You'll Get

- **Video Transcription**: Full script of what's said in the video
- **Ad Copy**: The text description from the ad
- **Run Duration**: How long the ad has been running
- **Platform**: Where the ad is shown (Facebook, Instagram, etc.)
- **Page Name**: Who published the ad
- **Link**: Direct link back to the original ad

### Troubleshooting

**"Module not found" errors:**
- Make sure you activated the virtual environment
- Run: `pip install -r requirements.txt`

**"ffmpeg not found":**
- Install ffmpeg: `brew install ffmpeg` (macOS)

**"Playwright browser not found":**
- Run: `playwright install chromium`

**Slow transcription:**
- First run downloads the Whisper model (~140MB)
- Subsequent runs are faster
- For faster speed, change `WHISPER_MODEL=tiny` in .env

**Can't scrape ad:**
- Make sure the URL is valid and the ad still exists
- Meta may have changed their page structure (scraper may need updates)

### Configuration

Edit `.env` to customize:

```env
WHISPER_MODEL=base    # Options: tiny, base, small, medium, large
PORT=5000             # Change port if needed
FLASK_DEBUG=True      # Set to False in production
```

### Performance

**Model Comparison:**
- `tiny`: Fastest, least accurate (~1-2 min for 30s video)
- `base`: Good balance (default) (~2-3 min for 30s video)
- `small`: Better accuracy (~3-5 min for 30s video)
- `medium`: High accuracy (~5-10 min for 30s video)
- `large`: Best accuracy (~10-15 min for 30s video)

### Need Help?

Check the main README.md for more detailed information.

---

Made with ❤️ | Powered by OpenAI Whisper

