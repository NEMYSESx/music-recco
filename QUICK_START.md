# 🚀 Quick Start Guide - Simple Music Recommendation System

## ⚡ Get Started in 2 Minutes!

### Step 1: Install Dependencies (if needed)

```bash
pip install -r requirements_simple.txt
```

**Already installed?** Skip to Step 2!

### Step 2: Run the App

**Windows:**
```bash
run_app.bat
```

**Mac/Linux:**
```bash
chmod +x run_app.sh
./run_app.sh
```

**Or directly:**
```bash
streamlit run app.py
```

### Step 3: Use the App! 🎵

1. The app will open in your browser automatically
2. Search for a song (e.g., "Heat Waves", "Blinding Lights")
3. Click "Select" on a track
4. Click "Get Recommendations"
5. Discover new music!

## ✅ What You Need

- ✅ Python 3.7+
- ✅ Internet connection
- ✅ Spotify API keys (already set up in `data/apikeys/.apikeys.json`)

## 🎯 Perfect for Demos!

This version is **perfect for showing to your teacher** because:
- ⚡ **Instant setup** - No waiting for model training
- 🎨 **Beautiful interface** - Professional web app
- 🎵 **Real-time recommendations** - Works immediately
- 📊 **Visual features** - Shows audio analysis

## 🆘 Troubleshooting

**App won't start?**
```bash
pip install streamlit spotipy pandas scikit-learn numpy
```

**API keys error?**
- Check that `data/apikeys/.apikeys.json` exists
- Verify the file has correct format

**No recommendations?**
- Try a different song
- Check internet connection

## 🎉 That's It!

You're ready to go! Just run `streamlit run app.py` and start discovering music!

