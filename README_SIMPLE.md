# 🎵 Simple Music Recommendation System

A fast, easy-to-use music recommendation system that uses Spotify's audio features API. **No model training required!**

## ✨ Features

- 🔍 Search for any song on Spotify
- 🎯 Get recommendations based on audio similarity
- 📊 View audio features (energy, danceability, valence, etc.)
- 🎧 Preview tracks directly in the app
- 🌐 Beautiful web interface built with Streamlit

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements_simple.txt
```

### 2. Verify API Keys

Make sure `data/apikeys/.apikeys.json` exists with your Spotify credentials:
```json
{
  "clientId": "your_client_id",
  "clientSecret": "your_client_secret"
}
```

### 3. Run the App

```bash
streamlit run app.py
```

The app will open in your browser automatically at `http://localhost:8501`

## 📖 How to Use

1. **Search**: Enter a song name or artist in the search box
2. **Select**: Click "Select" on a track from the search results
3. **Get Recommendations**: Click "Get Recommendations" button
4. **Explore**: Listen to previews and discover new music!

## 🎯 How It Works

The system uses Spotify's audio features API to analyze songs based on:
- **Acousticness**: How acoustic the track is
- **Danceability**: How suitable for dancing
- **Energy**: Intensity and power
- **Instrumentalness**: Amount of vocals
- **Liveness**: Presence of audience
- **Loudness**: Overall loudness
- **Speechiness**: Presence of spoken words
- **Tempo**: Beats per minute
- **Valence**: Musical positiveness

It then uses cosine similarity to find songs with similar audio characteristics.

## 📁 Files

- `app.py` - Streamlit web application
- `simple_recommender.py` - Core recommendation logic
- `requirements_simple.txt` - Python dependencies
- `data/apikeys/.apikeys.json` - Spotify API credentials (create this)

## 🔧 Testing

You can test the recommender directly:

```bash
python simple_recommender.py
```

## 🆚 Comparison with Full Version

| Feature | Simple Version | Full Version |
|---------|---------------|--------------|
| Setup Time | 2 minutes | 2-4 hours |
| Model Training | ❌ Not needed | ✅ Required |
| Data Download | ❌ Not needed | ✅ Required |
| Accuracy | Good | Excellent |
| Speed | Instant | Slower (needs model) |
| Best For | Quick demos | Production use |

## 🎓 Perfect for Demonstrations!

This simplified version is perfect for:
- ✅ Quick demos to teachers/professors
- ✅ Understanding how recommendation systems work
- ✅ Learning about audio features
- ✅ Testing without waiting for model training

## 📝 Notes

- Requires internet connection (uses Spotify API)
- Free tier Spotify API has rate limits
- Some tracks may not have preview URLs
- Recommendations are based on audio features only (not user behavior)

## 🐛 Troubleshooting

**Error: Could not load API keys**
- Make sure `data/apikeys/.apikeys.json` exists
- Check that the file has correct JSON format

**No recommendations found**
- Try a different song
- Check your internet connection
- Verify API keys are correct

**App won't start**
- Make sure all dependencies are installed: `pip install -r requirements_simple.txt`
- Check that Streamlit is installed: `pip install streamlit`

## 🎉 Enjoy!

Have fun discovering new music! 🎵

