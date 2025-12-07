# Meta Ads Transcription Tool - Frontend

This is the Vercel-hosted frontend for the Meta Ads Transcription Tool.

## Architecture

- **Frontend**: Static files hosted on Vercel (this repo)
- **Backend**: Python API hosted separately (Railway, Render, or local)

The frontend connects to the backend API via configurable URL.

## Deployment to Vercel

### Quick Deploy

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone)

### Manual Deploy

1. **Install Vercel CLI:**
   ```bash
   npm i -g vercel
   ```

2. **Login to Vercel:**
   ```bash
   vercel login
   ```

3. **Deploy:**
   ```bash
   cd vercel-frontend
   vercel --prod
   ```

4. **Done!** Your frontend is now live on Vercel.

## Backend Setup

The frontend needs a backend API. You have two options:

### Option A: Deploy Backend to Railway (Recommended)

1. **Install Railway CLI:**
   ```bash
   npm i -g @railway/cli
   ```

2. **Login:**
   ```bash
   railway login
   ```

3. **Deploy from main project directory:**
   ```bash
   cd ..  # Go back to main project folder
   railway init
   railway up
   ```

4. **Get your Railway URL:**
   ```bash
   railway domain
   ```

5. **Use this URL in the frontend** (e.g., `https://your-project.railway.app`)

### Option B: Run Backend Locally

1. **From main project directory:**
   ```bash
   cd ..  # Go back to main project folder
   source venv/bin/activate
   python app.py
   ```

2. **Use `http://localhost:5000` in the frontend**

## How to Use

1. Visit your Vercel URL
2. On first visit, enter your backend API URL:
   - Railway: `https://your-project.railway.app`
   - Local: `http://localhost:5000`
3. Click "Save"
4. Start transcribing ads!

## File Structure

```
vercel-frontend/
├── public/
│   ├── index.html     # Main UI
│   ├── script.js      # Frontend logic
│   └── style.css      # Styling
├── vercel.json        # Vercel configuration
└── README.md          # This file
```

## Features

- ✅ Static file hosting on Vercel
- ✅ Configurable backend URL
- ✅ localStorage for API URL persistence
- ✅ Connection testing
- ✅ Clean, modern UI
- ✅ Fully responsive design

## Configuration

On first use, the app will ask you to configure the backend API URL. This is saved in your browser's localStorage.

To change the API URL later:
- Press `Cmd+,` (Mac) or `Ctrl+,` (Windows/Linux)
- Or manually clear localStorage and refresh

## Troubleshooting

### "Could not connect to backend API"

**Causes:**
1. Backend is not running
2. Wrong API URL
3. CORS not enabled on backend
4. Firewall/network issues

**Solutions:**
1. Make sure backend is running and accessible
2. Check the API URL is correct
3. Ensure backend has `flask-cors` installed
4. Try accessing backend `/health` endpoint directly

### "CORS error"

Make sure your backend has CORS enabled:
```python
from flask_cors import CORS
CORS(app)
```

### Backend timing out

The backend may take 1-3 minutes to process videos. Make sure:
- Backend is on a platform that supports long requests (Railway, not Vercel)
- Not behind a proxy with short timeouts

## Environment Variables (Optional)

You can set a default API URL by creating a config file, but localStorage works for most cases.

## Cost

- **Vercel Frontend**: FREE (Hobby plan)
- **Railway Backend**: FREE tier available (500 hours/month)
- **Total**: $0/month for personal use

## Updating

### Update Frontend

```bash
cd vercel-frontend
vercel --prod
```

### Update Backend

```bash
cd ..  # Main project directory
railway up
```

## Production Notes

For production use, consider:
- Setting specific CORS origins (not `*`)
- Adding rate limiting
- Using environment variables
- Adding analytics
- Monitoring backend health

## Support

See main project documentation for:
- Full setup guide
- Troubleshooting
- Backend configuration
- API documentation

---

**Happy transcribing! 🎬**

