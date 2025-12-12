# 🚀 Quick Deployment Guide - Streamlit Cloud

## ✅ Pre-Deployment Checklist

- [x] All code files are ready
- [x] `requirements.txt` is up to date
- [x] `.gitignore` is configured
- [x] `.streamlit/config.toml` is created
- [x] No hardcoded localhost dependencies (webhook URL is configurable in UI)

## 📦 Files Ready for Deployment

Your project has these files ready:
- ✅ `app.py` - Main application
- ✅ `n8n_connector.py` - N8N connector
- ✅ `requirements.txt` - Dependencies
- ✅ `.streamlit/config.toml` - Streamlit config
- ✅ `.gitignore` - Git ignore rules
- ✅ `README.md` - Documentation

## 🚀 Deployment Steps

### 1. Push to GitHub

```bash
# If not already a git repo
git init
git add .
git commit -m "Ready for Streamlit Cloud deployment"

# Add your GitHub repo
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

### 2. Deploy to Streamlit Cloud

1. Go to **[share.streamlit.io](https://share.streamlit.io)**
2. Click **"New app"**
3. Fill in:
   - **Repository**: Your GitHub repo
   - **Branch**: `main`
   - **Main file path**: `app.py`
4. Click **"Deploy"**

### 3. Configure After Deployment

Once deployed, open your app and:
1. Go to the **sidebar**
2. Enter your **N8N webhook URL** (replace localhost with your N8N instance URL)
3. Test the connection using the **"Test N8N Connection"** button

## 🌐 Exposing Local N8N (If Needed)

If your N8N runs locally, expose it using one of these:

### Option 1: ngrok (Easiest)
```bash
ngrok http 5678
# Use the https URL it provides
```

### Option 2: Cloudflare Tunnel (Free)
```bash
cloudflared tunnel --url http://localhost:5678
```

### Option 3: Deploy N8N to Cloud
- Use n8n Cloud: https://n8n.io
- Or self-host on AWS/GCP/Azure

## ✨ That's It!

Your app should now be live on Streamlit Cloud! 🎉

## 🔗 Useful Links

- **Streamlit Cloud**: https://share.streamlit.io
- **Streamlit Docs**: https://docs.streamlit.io
- **n8n Cloud**: https://n8n.io

