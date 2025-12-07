# 🚀 Vercel Deployment Guide

## Complete Guide to Deploy Meta Ads Transcription Tool

This guide shows you how to deploy the **frontend to Vercel** and the **backend separately**.

---

## 📋 Architecture Overview

```
┌─────────────────┐          API Requests          ┌─────────────────┐
│                 │  ────────────────────────────>  │                 │
│  Vercel         │                                 │  Railway/Local  │
│  (Frontend)     │  <────────────────────────────  │  (Backend API)  │
│                 │          JSON Responses         │                 │
└─────────────────┘                                 └─────────────────┘
     Static HTML/JS/CSS                              Python + Whisper
     Hosted on Vercel                                Long-running processes
```

**Why this architecture?**
- ✅ Frontend on Vercel = Fast, free, global CDN
- ✅ Backend on Railway = Supports long processes, Whisper, Playwright
- ✅ Separate deployments = Easy to update each independently

---

## 🎯 Quick Start (3 Steps)

### Step 1: Deploy Frontend to Vercel

```bash
cd vercel-frontend
vercel login
vercel --prod
```

### Step 2: Deploy Backend to Railway

```bash
cd ..  # Back to main directory
railway login
railway init
railway up
```

### Step 3: Configure

Visit your Vercel URL and enter your Railway backend URL.

**Done!** 🎉

---

## 📝 Detailed Instructions

### Part 1: Deploy Frontend to Vercel

#### Option A: Using Vercel CLI (Recommended)

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Navigate to frontend folder:**
   ```bash
   cd "/Users/kostastanojevic/Desktop/Cursor AI - Projects/Ads Transcription Tool/vercel-frontend"
   ```

3. **Login to Vercel:**
   ```bash
   vercel login
   ```
   - Opens browser
   - Login with GitHub/GitLab/Email

4. **Deploy:**
   ```bash
   vercel
   ```
   - Select your account
   - Confirm project name
   - Accept defaults

5. **Deploy to production:**
   ```bash
   vercel --prod
   ```

6. **Get your URL:**
   - Vercel will give you a URL like: `https://your-project.vercel.app`
   - Bookmark this!

#### Option B: Using Vercel Dashboard

1. Go to [vercel.com](https://vercel.com)
2. Click "Add New Project"
3. Import from Git (or upload folder)
4. Select `vercel-frontend` directory
5. Click "Deploy"
6. Done!

#### Option C: Using Git Integration

1. Push `vercel-frontend` to GitHub
2. Connect repository to Vercel
3. Auto-deploys on every push
4. Most automated option

---

### Part 2: Deploy Backend API

You have three options for the backend:

#### Option A: Railway (Recommended - Free Tier)

**Why Railway?**
- ✅ Free 500 hours/month
- ✅ Supports Python, Whisper, Playwright
- ✅ No timeout limits
- ✅ Easy deployment

**Steps:**

1. **Install Railway CLI:**
   ```bash
   npm install -g @railway/cli
   ```

2. **Navigate to main project:**
   ```bash
   cd "/Users/kostastanojevic/Desktop/Cursor AI - Projects/Ads Transcription Tool"
   ```

3. **Login:**
   ```bash
   railway login
   ```

4. **Initialize project:**
   ```bash
   railway init
   ```
   - Name your project
   - Select region (closest to you)

5. **Deploy:**
   ```bash
   railway up
   ```
   - Uploads code
   - Installs dependencies
   - Starts server

6. **Add a domain:**
   ```bash
   railway domain
   ```
   - Generates public URL
   - Copy this URL (e.g., `https://your-project.railway.app`)

7. **View logs:**
   ```bash
   railway logs
   ```

**Railway Configuration:**

Create `railway.json` in main directory:
```json
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "python app.py",
    "restartPolicyType": "ON_FAILURE"
  }
}
```

Create `Procfile`:
```
web: python app.py
```

#### Option B: Render.com (Free Tier)

1. Go to [render.com](https://render.com)
2. Create new Web Service
3. Connect your GitHub repo
4. Configure:
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt && playwright install chromium`
   - Start Command: `python app.py`
5. Deploy

#### Option C: Run Locally (Development)

1. **From main directory:**
   ```bash
   source venv/bin/activate
   python app.py
   ```

2. **Use `http://localhost:5000` in frontend**

3. **Keep terminal running**

**Note:** Local backend only works when your computer is on and app is running.

---

### Part 3: Connect Frontend to Backend

1. **Visit your Vercel frontend URL**

2. **You'll see a configuration screen**

3. **Enter your backend URL:**
   - Railway: `https://your-project.railway.app`
   - Render: `https://your-project.onrender.com`
   - Local: `http://localhost:5000`

4. **Click "Save"**

5. **Test connection** - it will verify the backend is accessible

6. **Start using!**

---

## 🔧 Configuration Files

### For Vercel Frontend

**vercel.json** (already created):
```json
{
  "version": 2,
  "public": true,
  "rewrites": [
    {
      "source": "/(.*)",
      "destination": "/public/$1"
    }
  ]
}
```

### For Railway Backend

**Procfile** (create in main directory):
```
web: python app.py
```

**railway.json** (create in main directory):
```json
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "python app.py",
    "restartPolicyType": "ON_FAILURE"
  }
}
```

---

## 🌍 Environment Variables

### Backend (Railway/Render)

Set these in Railway dashboard:

```bash
WHISPER_MODEL=base
PORT=5000
FLASK_ENV=production
FLASK_DEBUG=False
```

### Frontend (Vercel)

No environment variables needed - API URL is configured in browser.

---

## 🔐 Security Considerations

### For Production

1. **Update CORS settings in app.py:**
   ```python
   CORS(app, resources={
       r"/*": {
           "origins": ["https://your-frontend.vercel.app"],  # Your Vercel URL
           "methods": ["GET", "POST", "OPTIONS"],
           "allow_headers": ["Content-Type"]
       }
   })
   ```

2. **Add rate limiting** (optional):
   ```bash
   pip install flask-limiter
   ```

3. **Add authentication** (if needed)

4. **Monitor usage** on Railway/Vercel dashboards

---

## 💰 Cost Breakdown

### Free Tier Limits

**Vercel (Frontend):**
- ✅ FREE
- 100 GB bandwidth/month
- Unlimited requests
- Perfect for personal use

**Railway (Backend):**
- ✅ FREE
- 500 hours/month (~20 days)
- $5/month for 100 extra hours if needed
- More than enough for personal use

**Total: $0/month** for moderate use!

---

## 🔄 Updating Your Deployment

### Update Frontend

```bash
cd vercel-frontend
# Make changes to files
vercel --prod
```

### Update Backend

```bash
cd ..  # Main directory
# Make changes to Python files
railway up
```

---

## 🧪 Testing

### Test Frontend Locally

```bash
cd vercel-frontend/public
python3 -m http.server 8000
# Visit http://localhost:8000
```

### Test Backend Locally

```bash
cd ..  # Main directory
source venv/bin/activate
python app.py
# Visit http://localhost:5000/health
```

### Test Integration

1. Frontend local → Backend local
2. Frontend local → Backend Railway
3. Frontend Vercel → Backend local (won't work - need public URL)
4. Frontend Vercel → Backend Railway ✅ (production setup)

---

## 🐛 Troubleshooting

### "Could not connect to backend API"

**Cause:** Backend not accessible

**Solutions:**
1. Check backend is running: `railway logs`
2. Check backend URL is correct
3. Test backend directly: `curl https://your-backend.railway.app/health`
4. Check CORS is enabled

### "CORS error"

**Cause:** Backend blocking requests from frontend

**Solution:**
```bash
pip install flask-cors
```

Make sure `app.py` has:
```python
from flask_cors import CORS
CORS(app)
```

### "Railway build failed"

**Common causes:**
1. Missing dependencies in `requirements.txt`
2. Wrong Python version
3. Missing system packages

**Solution:**
```bash
railway logs  # Check error
```

### "Vercel deployment failed"

**Common causes:**
1. Wrong directory structure
2. Missing `vercel.json`

**Solution:**
- Make sure you're in `vercel-frontend` directory
- Check `vercel.json` exists

### "Backend timing out"

**Cause:** Long transcription time

**Solution:**
- This is normal for long videos
- Railway supports long processes
- Increase timeout in frontend if needed

---

## 📊 Monitoring

### Vercel Dashboard
- View deployment status
- Check analytics
- See error logs
- Monitor bandwidth

### Railway Dashboard
- View logs: `railway logs`
- Check memory/CPU usage
- Monitor uptime
- View deployment history

---

## 🎓 Best Practices

1. **Use Railway for backend** - Vercel can't handle it
2. **Keep frontend simple** - Just HTML/CSS/JS
3. **Monitor costs** - Stay within free tiers
4. **Set CORS properly** - Don't use `*` in production
5. **Version your code** - Use Git
6. **Test locally first** - Before deploying
7. **Check logs** - When issues arise
8. **Update dependencies** - Regularly

---

## 🚀 Go Live Checklist

Frontend:
- [ ] Code pushed to Vercel
- [ ] Deployment successful
- [ ] URL accessible
- [ ] UI loads correctly
- [ ] No console errors

Backend:
- [ ] Code deployed to Railway
- [ ] Dependencies installed
- [ ] `/health` endpoint working
- [ ] CORS enabled
- [ ] Logs show no errors

Integration:
- [ ] Frontend can connect to backend
- [ ] Test with one ad
- [ ] Transcription works
- [ ] Copy buttons work
- [ ] Error handling works

---

## 📞 Support

**Frontend issues:**
- Check browser console
- Verify API URL configuration
- Test backend directly

**Backend issues:**
- Check Railway logs: `railway logs`
- Test `/health` endpoint
- Verify dependencies installed

**Integration issues:**
- Check CORS settings
- Verify URLs are correct
- Test with curl/Postman

---

## 🎉 You're Ready!

Follow these steps:

1. Deploy frontend to Vercel
2. Deploy backend to Railway
3. Configure API URL in frontend
4. Start transcribing!

**Commands cheat sheet:**

```bash
# Frontend
cd vercel-frontend
vercel --prod

# Backend
cd ..
railway up

# View backend URL
railway domain

# View logs
railway logs
```

---

**Questions?** Check the main project documentation or Railway/Vercel docs.

**Happy deploying! 🚀**

