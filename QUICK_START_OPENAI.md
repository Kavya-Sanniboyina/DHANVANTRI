# ⚡ Quick Start: OpenAI Integration

## 🎯 3 Simple Steps to Enable Fast AI Responses

### Step 1: Get Your API Key (2 minutes)
1. Visit: https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key (starts with `sk-...`)

### Step 2: Update .env File (1 minute)
Open `.env` in the project root and update:
```bash
OPENAI_API_KEY=sk-your-actual-key-here
AI_MODEL_TYPE=openai
```

### Step 3: Restart Backend (30 seconds)
```bash
cd backend\backend
python main.py
```

Look for: `✅ OpenAI API configured` ✓

## ✅ That's It!

Your Dhanvantri AI now responds **5-10x faster**! 🚀

---

## 💡 Quick Tips

**Cost**: ~$0.001 per conversation (less than 1 cent)
**Speed**: 1-2 seconds vs 5-15 seconds
**Quality**: Better understanding of complex queries

## 🔄 Switch Back to Free Local Model

Change in `.env`:
```bash
AI_MODEL_TYPE=local
```

## 📚 Full Documentation

See `OPENAI_SETUP_GUIDE.md` for detailed instructions, troubleshooting, and advanced configuration.

## 🆘 Need Help?

Common issues:
- **"API key not configured"**: Check `.env` file has correct key
- **"Credits exhausted"**: Add billing at https://platform.openai.com/account/billing
- **"Rate limit"**: Wait 30 seconds and try again

---

**Ready to test?** Ask Dhanvantri: "What are natural remedies for headache?" ⚡
