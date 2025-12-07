# Meta Ads Transcription Tool

A web application that extracts and transcribes video ads from Meta Ads Library. Simply paste a Meta Ads Library URL to get the full video transcription, ad copy, run duration, and more.

## Features

- 🎥 Extracts video from Meta Ads Library
- 📝 Transcribes video content using Whisper AI (local, free)
- 📋 Extracts ad copy and description
- ⏱️ Shows how long the ad has been running
- 🔗 Provides link to the original ad
- 📋 Easy copy-to-clipboard functionality

## Prerequisites

- Python 3.8 or higher
- FFmpeg (required for audio processing)

### Install FFmpeg

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH.

## Installation

1. Clone or download this repository

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install Playwright browsers:
```bash
playwright install chromium
```

5. Copy `.env.example` to `.env` (optional, uses defaults):
```bash
cp .env.example .env
```

## Usage

1. Start the application:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Paste a Meta Ads Library URL (e.g., `https://www.facebook.com/ads/library/?id=XXXXX`)

4. Click "Transcribe Ad" and wait for processing

5. View and copy the results:
   - Video transcription
   - Ad copy
   - Run duration
   - Original ad link

## How It Works

1. **Scraping**: Uses Playwright to load the Meta Ads Library page and extract video URLs, ad copy, and metadata
2. **Download**: Downloads the video file using yt-dlp
3. **Transcription**: Processes the video with OpenAI Whisper (local model)
4. **Display**: Shows all extracted information in a clean, copyable format

## Troubleshooting

### "FFmpeg not found"
Make sure FFmpeg is installed and accessible in your PATH.

### "Playwright browser not found"
Run `playwright install chromium` to install the required browser.

### Slow transcription
The first run downloads the Whisper model (~140MB for base model). Subsequent transcriptions are faster. For better speed, use the "tiny" model in `.env` (less accurate).

## Configuration

Edit `.env` to customize:
- `WHISPER_MODEL`: Choose model size (tiny, base, small, medium, large)
  - tiny: Fastest, least accurate
  - base: Good balance (default)
  - small: Better accuracy, slower
  - medium/large: Best accuracy, much slower

## License

MIT License - feel free to use and modify as needed.

