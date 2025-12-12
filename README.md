# 🚀 AI Pipeline Automation Tool

A powerful Streamlit application that integrates with N8N workflows to automate AI pipelines, data processing, and workflow automation.

## Features

- 🎯 **Workflow Execution**: Execute N8N workflows directly from a beautiful web interface
- 📊 **Analytics Dashboard**: Track workflow performance and metrics
- 🔌 **N8N Integration**: Seamless connection to N8N webhooks
- 🎨 **Modern UI**: Beautiful dark theme with gradient backgrounds
- ⚡ **Real-time Monitoring**: Track workflow execution in real-time

## 🚀 Deployment to Streamlit Cloud

### Prerequisites

1. A GitHub account
2. A Streamlit Cloud account (free at [share.streamlit.io](https://share.streamlit.io))
3. Your N8N instance running (can be local or cloud-hosted)

### Step-by-Step Deployment

#### 1. Push to GitHub

First, make sure your code is in a GitHub repository:

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - AI Pipeline Automation Tool"

# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Push to GitHub
git branch -M main
git push -u origin main
```

#### 2. Deploy to Streamlit Cloud

1. **Go to Streamlit Cloud**: Visit [share.streamlit.io](https://share.streamlit.io)
2. **Sign in**: Use your GitHub account to sign in
3. **New App**: Click "New app" button
4. **Configure Deployment**:
   - **Repository**: Select your GitHub repository
   - **Branch**: Select `main` (or your default branch)
   - **Main file path**: Enter `app.py`
   - **App URL**: Choose a custom subdomain (optional)
5. **Deploy**: Click "Deploy"

#### 3. Configure N8N Webhook URL

After deployment, you'll need to configure your N8N webhook URL:

1. **Get your N8N webhook URL**:
   - If N8N is running locally, you'll need to expose it (see "Exposing Local N8N" below)
   - If N8N is cloud-hosted, use that URL
   - Example: `https://your-n8n-instance.com/webhook/madison-pipeline`

2. **Update in Streamlit App**:
   - Open your deployed Streamlit app
   - Go to the sidebar
   - Enter your N8N webhook URL in the "N8N Webhook URL" field

### Exposing Local N8N to Internet

If your N8N is running locally, you need to expose it for Streamlit Cloud to access it:

#### Option 1: Use ngrok (Recommended for Testing)

```bash
# Install ngrok
# Download from https://ngrok.com/download

# Expose N8N
ngrok http 5678

# Use the ngrok URL (e.g., https://abc123.ngrok.io/webhook/madison-pipeline)
```

#### Option 2: Use Cloudflare Tunnel (Free)

```bash
# Install cloudflared
# Follow: https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/installation/

# Create tunnel
cloudflared tunnel --url http://localhost:5678
```

#### Option 3: Deploy N8N to Cloud

- **n8n Cloud**: Official hosted solution at [n8n.io](https://n8n.io)
- **Self-hosted**: Deploy to AWS, GCP, Azure, or DigitalOcean

## 📋 Project Structure

```
MadissonToolIntegration/
├── app.py                 # Main Streamlit application
├── n8n_connector.py       # N8N webhook connector
├── requirements.txt       # Python dependencies
├── test_webhook.py       # Webhook testing script
├── .streamlit/
│   └── config.toml       # Streamlit configuration
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## 🔧 Local Development

### Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   cd MadissonToolIntegration
   ```

2. **Create virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**:
   ```bash
   streamlit run app.py
   ```

5. **Access the app**: Open [http://localhost:8501](http://localhost:8501)

## 🧪 Testing

Test your N8N webhook connection:

```bash
python test_webhook.py
```

Or use the test button in the Streamlit app sidebar.

## 📝 Usage

1. **Configure N8N Webhook**: Enter your webhook URL in the sidebar
2. **Select Input Method**: Choose Manual Entry, CSV Upload, or API Connection
3. **Choose Workflow**: Select the workflow type from the dropdown
4. **Execute**: Click "Execute Workflow" and monitor progress

## 🔐 Security Notes

- **Webhook URLs**: Store sensitive webhook URLs securely
- **API Keys**: Never commit API keys to the repository
- **N8N Access**: Ensure your N8N instance has proper authentication

## 🐛 Troubleshooting

### Common Issues

1. **Connection Timeout**:
   - Check if N8N is running and accessible
   - Verify webhook URL is correct
   - Ensure N8N workflow has "Respond to Webhook" node

2. **404 Not Found**:
   - Verify webhook path matches N8N configuration
   - For test mode, click "Execute workflow" in N8N first
   - Switch to production webhook URL

3. **Import Errors**:
   - Ensure all dependencies are in `requirements.txt`
   - Check Python version compatibility (3.8+)

## 📚 Documentation

See the "Documentation" tab in the app for:
- Quick Start Guide
- N8N Setup Instructions
- Troubleshooting Guide
- API Reference

## 👤 Author

**Shriram Azhagarasan** - AI-to-Production Pipeline Specialist

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## ⭐ Support

If you find this project helpful, please give it a star!

---

**Deployed on Streamlit Cloud** 🚀

