# Equity Research Analysis Tool - Setup Guide

## 🎯 What This Tool Does
Analyzes news articles and financial reports, then answers your questions about them using AI - completely free!

## 📋 Prerequisites
- Python 3.8 or higher
- Internet connection

## 🚀 Quick Start Guide

### Step 1: Get Your Free Google API Key
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Get API Key" or "Create API Key"
3. Copy the key (it starts with "AIza...")
4. Keep it safe - you'll paste it into the app

**Note:** Google's Gemini API is FREE with generous limits (60 requests per minute)!

### Step 2: Install Python Dependencies

Open your terminal/command prompt and run:

```bash
# Install all required packages
pip install -r requirements.txt
```

**If you get errors on Windows**, you may need to install these separately:
```bash
pip install streamlit langchain langchain-google-genai google-generativeai faiss-cpu tiktoken
```

### Step 3: Run the Application

```bash
streamlit run equity_research_app.py
```

The app will open in your browser automatically (usually at http://localhost:8501)

## 🎮 How to Use

1. **Enter API Key**: Paste your Google API key in the sidebar
2. **Add URLs**: Enter 1-3 news article URLs (financial news, company reports, etc.)
3. **Process**: Click "Process URLs" button
4. **Ask Questions**: Type your questions in the main area!

## 📰 Example URLs to Try

```
https://www.reuters.com/markets/us/
https://www.bloomberg.com/technology
https://www.cnbc.com/world/?region=world
```

## 💡 Example Questions

- "What are the main financial highlights mentioned?"
- "Summarize the key points from these articles"
- "What is the overall sentiment about the company?"
- "What risks or challenges are mentioned?"
- "Compare the different perspectives in these articles"

## 🔧 Troubleshooting

### "Module not found" errors
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### API Key errors
- Make sure you copied the entire key
- Verify your key at [Google AI Studio](https://makersuite.google.com/app/apikey)
- Check you haven't exceeded the free tier limits

### URL Loading Issues
- Make sure URLs are publicly accessible (not behind paywalls)
- Try different news sources
- Check your internet connection

## 🆓 Free Tier Limits

**Google Gemini Free Tier:**
- 60 requests per minute
- 1,500 requests per day
- Completely free - no credit card required!

This is more than enough for personal research and analysis!

## 🏗️ Project Structure

```
equity_research_app.py    # Main application
requirements.txt          # Dependencies
README.md                # This file
faiss_store_gemini.pkl   # Generated after processing URLs (knowledge base)
```

## 🌟 Features

✅ Free to use (no payment required)
✅ Process multiple URLs at once
✅ AI-powered question answering
✅ Source attribution
✅ Simple web interface
✅ Save and reuse processed data

## 📚 What's Different from the Original YouTube Project?

Original uses: **OpenAI API** (requires payment)
This version uses: **Google Gemini** (completely free!)

Everything else works the same - same features, same quality!

## 🤝 Need Help?

If you get stuck, check:
1. Python version: `python --version` (needs 3.8+)
2. Pip installation: `pip --version`
3. All packages installed: `pip list`

## 📖 Learning Resources

- [Langchain Documentation](https://python.langchain.com/)
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

**Happy Researching! 🚀**
