# 🎬 Meta Ads Transcription Tool

A powerful web application that extracts and transcribes video advertisements from Meta's Ads Library using AI.

[![Deploy Frontend to Vercel](https://vercel.com/button)](https://vercel.com/new/clone)

## ✨ Features

- 🎥 **Video Transcription** - Automatically transcribe video ads using Whisper AI
- 📝 **Ad Copy Extraction** - Extract text descriptions from ads
- ⏱️ **Run Duration** - See how long ads have been running
- 📱 **Platform Detection** - Identify Facebook, Instagram, etc.
- 🔗 **Direct Links** - Get links back to original ads
- 📋 **Copy to Clipboard** - Easy one-click copying
- 🌐 **Split Architecture** - Frontend on Vercel, Backend on Render/Railway

## 🚀 Quick Start

### For Users

1. Visit the deployed app (see Deployments section)
2. Enter a Meta Ads Library URL
3. Click "Transcribe Ad"
4. Wait 1-3 minutes
5. Get your results!

### For Developers

**Local Setup:**
```bash
./setup.sh
source venv/bin/activate
python app.py
```

**Deploy:**
- **Frontend:** Deploy `vercel-frontend/` to Vercel
- **Backend:** Deploy main directory to Render/Railway

See [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md) for detailed instructions.

## 📁 Project Structure

```
├── app.py                    # Flask backend API
├── scraper.py               # Meta Ads scraper
├── transcriber.py           # Whisper transcription
├── templates/               # Original Flask templates
├── static/                  # Original static files
├── vercel-frontend/         # Standalone frontend for Vercel
│   └── public/             # HTML, CSS, JS
├── requirements.txt         # Python dependencies
└── docs/                   # Extensive documentation
```

## 🛠️ Tech Stack

- **Backend:** Python, Flask, Playwright, OpenAI Whisper
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **Deployment:** Vercel (frontend), Render/Railway (backend)

## 📖 Documentation

- [QUICKSTART.md](QUICKSTART.md) - Get started in 5 minutes
- [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md) - Deploy to Vercel + Render
- [OVERVIEW.md](OVERVIEW.md) - Complete project overview
- [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) - Real-world usage examples
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Common issues and solutions

## 🎯 Use Cases

- **Competitive Analysis** - Study competitor ad messaging
- **Market Research** - Identify industry trends
- **Content Creation** - Get inspiration for your own ads
- **Training** - Build libraries of effective ad copy

## 💰 Cost

- **Vercel Frontend:** FREE
- **Render/Railway Backend:** FREE tier available
- **Total:** $0/month for personal use

## 🚀 Deployments

### Deploy Frontend to Vercel

```bash
cd vercel-frontend
npm i -g vercel
vercel --prod
```

### Deploy Backend to Render

1. Go to [render.com](https://render.com)
2. New Web Service
3. Connect this GitHub repo
4. Build: `pip install -r requirements.txt && playwright install chromium`
5. Start: `python app.py`
6. Deploy!

See [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md) for detailed steps.

## 📋 Requirements

- Python 3.8+
- FFmpeg
- 4GB+ RAM (for Whisper)
- Internet connection

## 🤝 Contributing

Feel free to fork, improve, and submit PRs!

## 📄 License

MIT License - Use freely for personal or commercial projects

## 🙏 Acknowledgments

- OpenAI Whisper for transcription
- Meta Ads Library for ad data
- Playwright for web scraping

## ⭐ Star This Repo

If you find this useful, please star the repo!

---

**Made with ❤️ for ad analysis | Powered by Whisper AI**

