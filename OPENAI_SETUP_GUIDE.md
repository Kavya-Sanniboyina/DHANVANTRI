# 🚀 OpenAI Integration Guide for Dhanvantri AI

## Overview
Your Dhanvantri AI chatbot now supports **OpenAI API** for significantly faster responses! This guide will help you set it up.

## ⚡ Speed Comparison

| Mode | Speed | Cost | Setup Difficulty |
|------|-------|------|------------------|
| **OpenAI API** | ⚡⚡⚡ Very Fast (1-2 seconds) | ~$0.002 per conversation | Easy |
| **Local Model** | 🐌 Slower (5-15 seconds) | Free | Medium |

## 📋 Setup Instructions

### Step 1: Get Your OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Sign up or log in to your account
3. Click **"Create new secret key"**
4. Copy the API key (starts with `sk-...`)
5. **Important**: Add billing information to your OpenAI account
   - Go to [Billing Settings](https://platform.openai.com/account/billing/overview)
   - Add a payment method
   - Set a usage limit (recommended: $5-10/month for personal use)

### Step 2: Configure Your Environment

1. Open the `.env` file in the root directory of your project
2. Find the OpenAI configuration section:
   ```bash
   # OpenAI Configuration (for faster AI responses)
   OPENAI_API_KEY=your-openai-api-key-here
   AI_MODEL_TYPE=openai
   OPENAI_MODEL=gpt-3.5-turbo
   ```

3. Replace `your-openai-api-key-here` with your actual API key:
   ```bash
   OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
   AI_MODEL_TYPE=openai
   OPENAI_MODEL=gpt-3.5-turbo
   ```

### Step 3: Install OpenAI Package

Navigate to the backend directory and install the OpenAI package:

```bash
cd backend\backend
pip install openai>=1.3.0
```

Or install all requirements:
```bash
pip install -r requirements.txt
```

### Step 4: Restart the Backend Server

1. Stop the current backend server (Ctrl+C)
2. Restart it:
   ```bash
   python main.py
   ```

3. Look for this message in the console:
   ```
   ✅ OpenAI API configured with model: gpt-3.5-turbo
   🚀 Fast AI responses enabled!
   ```

## 🎯 Configuration Options

### Model Selection

You can choose different OpenAI models based on your needs:

| Model | Speed | Intelligence | Cost per 1K tokens |
|-------|-------|--------------|---------------------|
| `gpt-3.5-turbo` | ⚡⚡⚡ Fastest | Good | $0.0015 |
| `gpt-4o-mini` | ⚡⚡ Fast | Better | $0.00015 |
| `gpt-4` | ⚡ Slower | Best | $0.03 |

**Recommended**: `gpt-3.5-turbo` for the best balance of speed and cost.

### Switching Between Modes

Edit the `.env` file:

**For OpenAI (Fast)**:
```bash
AI_MODEL_TYPE=openai
```

**For Local Model (Free)**:
```bash
AI_MODEL_TYPE=local
```

## 💰 Cost Estimation

For typical Ayurvedic health queries:
- Average conversation: 500-1000 tokens
- Cost per conversation: ~$0.001-0.002 (less than 1 cent)
- 100 conversations: ~$0.10-0.20
- Monthly usage (500 conversations): ~$1-2

**Tip**: Set a monthly budget limit in your OpenAI account to avoid surprises!

## 🔧 Troubleshooting

### Error: "OpenAI API key not configured"
- Make sure you've added your API key to the `.env` file
- Ensure the key starts with `sk-`
- Restart the backend server after updating `.env`

### Error: "Rate limit exceeded"
- You've hit OpenAI's rate limit
- Wait a few seconds and try again
- Consider upgrading your OpenAI plan

### Error: "Credits exhausted"
- Add credits to your OpenAI account
- Go to [Billing Settings](https://platform.openai.com/account/billing/overview)

### Fallback to Local Model
If OpenAI API fails, the system will automatically fall back to the local model:
```
⚠️ OpenAI API key not configured. Falling back to local model.
```

## 🎨 Features

### With OpenAI Integration:
✅ **Ultra-fast responses** (1-2 seconds)
✅ **Better understanding** of complex health queries
✅ **More accurate** Ayurvedic recommendations
✅ **Multilingual support** (all Indian languages)
✅ **Consistent quality**

### Local Model (Fallback):
✅ **Completely free**
✅ **Works offline**
✅ **Privacy-focused** (no data sent to external servers)
❌ Slower responses (5-15 seconds)
❌ Less sophisticated understanding

## 🔒 Security Best Practices

1. **Never commit your API key** to version control
2. **Use environment variables** (already configured)
3. **Set spending limits** in OpenAI dashboard
4. **Rotate keys regularly** for production use
5. **Monitor usage** in OpenAI dashboard

## 📊 Monitoring Usage

Track your OpenAI usage:
1. Go to [OpenAI Usage Dashboard](https://platform.openai.com/usage)
2. View daily/monthly token usage
3. Set up email alerts for spending limits

## 🎉 You're All Set!

Once configured, your Dhanvantri AI will provide lightning-fast, accurate Ayurvedic health guidance!

### Quick Test:
1. Open the Dhanvantri AI chat
2. Ask: "What are natural remedies for headache?"
3. You should get a response in 1-2 seconds! ⚡

---

**Need Help?** Check the backend console logs for detailed error messages.
