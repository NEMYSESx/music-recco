"""
Streamlit Web App for Music Recommendation System
Simple, fast, and no model training needed!
"""

import streamlit as st
import json
from simple_recommender import SimpleMusicRecommender, load_api_keys
import pandas as pd


# Page configuration
st.set_page_config(
    page_title="Music Recommendation System",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1DB954;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .track-card {
        padding: 1rem;
        border-radius: 10px;
        background-color: #f0f0f0;
        margin: 1rem 0;
    }
    .similarity-badge {
        display: inline-block;
        padding: 0.25rem 0.5rem;
        border-radius: 5px;
        background-color: #1DB954;
        color: white;
        font-weight: bold;
    }
    /* Fix spacing and prevent overlap */
    .stImage {
        margin-bottom: 1rem !important;
        margin-top: 0.5rem !important;
    }
    .element-container {
        margin-bottom: 1rem !important;
    }
    /* Add padding to containers */
    div[data-testid="stVerticalBlock"] > div {
        padding: 0.5rem 0 !important;
    }
    /* Prevent column overlap */
    [data-testid="column"] {
        padding: 0.5rem !important;
    }
    /* Add spacing between search results */
    div[data-testid="stVerticalBlock"] {
        margin-bottom: 1rem !important;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'recommender' not in st.session_state:
    client_id, client_secret = load_api_keys()
    if client_id and client_secret:
        st.session_state.recommender = SimpleMusicRecommender(client_id, client_secret)
    else:
        st.error("❌ Error: Could not load API keys from data/apikeys/.apikeys.json")
        st.stop()

if 'selected_track' not in st.session_state:
    st.session_state.selected_track = None

if 'recommendations' not in st.session_state:
    st.session_state.recommendations = []

# Header
st.markdown('<h1 class="main-header">🎵 Music Recommendation System</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Discover new music based on sound similarity using Spotify\'s audio features</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    num_recommendations = st.slider("Number of Recommendations", 5, 20, 10)
    
    st.markdown("---")
    st.markdown("### 📊 About")
    st.markdown("""
    This app uses Spotify's audio features to find similar songs:
    - **Acousticness**: How acoustic the track is
    - **Danceability**: How suitable for dancing
    - **Energy**: Intensity and power
    - **Valence**: Musical positiveness
    - And more!
    """)
    
    st.markdown("---")
    st.markdown("### 🔍 How to Use")
    st.markdown("""
    1. Search for a song
    2. Select a track from results
    3. Get recommendations!
    """)

# Main content
col1, col2 = st.columns([2, 1], gap="large")

with col1:
    st.header("🔍 Search for a Song")
    search_query = st.text_input(
        "Enter song name or artist",
        placeholder="e.g., Heat Waves, Billie Eilish, etc.",
        key="search_input"
    )
    
    if search_query:
        with st.spinner("Searching..."):
            tracks = st.session_state.recommender.search_track(search_query)
        
        if tracks:
            st.success(f"Found {len(tracks)} tracks!")
            
            # Display search results with better layout
            for i, track in enumerate(tracks):
                # Create a card-like container
                with st.container():
                    # Use wider gap and better column ratio
                    col_img, col_info = st.columns([0.7, 3.3], gap="large")
                    
                    with col_img:
                        # Image column - smaller and centered
                        st.write("")  # Top padding
                        if track['album_art']:
                            st.image(track['album_art'], width=90)
                        else:
                            st.write("")  # Empty space if no image
                        st.write("")  # Bottom padding
                    
                    with col_info:
                        # Text column - all content here
                        st.markdown(f"**{track['name']}**")
                        st.markdown(f"by {track['artist']}")
                        st.markdown(f"*{track['album']}*")
                        st.write("")  # Spacing before button
                        if st.button("Select", key=f"select_{i}", use_container_width=False):
                            st.session_state.selected_track = track
                            st.session_state.recommendations = []
                            st.rerun()
                    
                    # Clear separator between items
                    st.write("")  # Extra spacing
                    st.divider()
                    st.write("")  # Extra spacing
        else:
            st.warning("No tracks found. Try a different search term.")

with col2:
    st.header("🎯 Selected Track")
    
    if st.session_state.selected_track:
        track = st.session_state.selected_track
        
        # Album art with proper spacing
        if track['album_art']:
            st.image(track['album_art'], use_container_width=True)
            st.markdown("")  # Add spacing after image
        
        st.markdown(f"### {track['name']}")
        st.markdown(f"**Artist:** {track['artist']}")
        st.markdown(f"**Album:** {track['album']}")
        st.markdown("")  # Add spacing
        
        if track['preview_url']:
            st.audio(track['preview_url'], format='audio/mp3')
            st.markdown("")  # Add spacing after audio
        
        if track['external_url']:
            st.markdown(f"[🎵 Open in Spotify]({track['external_url']})")
            st.markdown("")  # Add spacing
        
        # Get track features
        track_info = st.session_state.recommender.get_track_info(track['id'])
        if track_info and track_info['features']:
            st.markdown("### Audio Features")
            features = track_info['features']
            
            # Display key features with better spacing
            col_f1, col_f2 = st.columns(2, gap="small")
            with col_f1:
                st.metric("Energy", f"{features['energy']:.2f}")
                st.metric("Danceability", f"{features['danceability']:.2f}")
                st.metric("Valence", f"{features['valence']:.2f}")
            with col_f2:
                st.metric("Acousticness", f"{features['acousticness']:.2f}")
                st.metric("Speechiness", f"{features['speechiness']:.2f}")
                st.metric("Liveness", f"{features['liveness']:.2f}")
            st.markdown("")  # Add spacing after metrics
        
        # Get recommendations button
        st.markdown("")  # Add spacing before button
        if st.button("🎯 Get Recommendations", type="primary", use_container_width=True):
            with st.spinner("Finding similar songs..."):
                recommendations = st.session_state.recommender.get_recommendations_by_features(
                    track['id'],
                    num_recommendations=num_recommendations
                )
                st.session_state.recommendations = recommendations
                st.rerun()
    else:
        st.info("👆 Search and select a track to get started!")

# Recommendations section
if st.session_state.recommendations:
    st.markdown("---")
    st.header("🎵 Recommendations")
    st.markdown(f"*Based on audio similarity to '{st.session_state.selected_track['name']}'*")
    
    # Display recommendations in a grid
    cols = st.columns(2)
    
    for i, rec in enumerate(st.session_state.recommendations):
        col_idx = i % 2
        with cols[col_idx]:
            with st.container():
                # Title and artist
                st.markdown(f"### {i+1}. {rec['name']}")
                st.markdown(f"**by {rec['artist']}**")
                st.markdown("")  # Add spacing
                
                # Album art with proper spacing
                if rec['album_art']:
                    st.image(rec['album_art'], use_container_width=True)
                    st.markdown("")  # Add spacing after image
                
                # Similarity score
                similarity_pct = rec['similarity'] * 100
                st.markdown(f"**Similarity:** {similarity_pct:.1f}%")
                
                # Progress bar for similarity
                st.progress(rec['similarity'])
                st.markdown("")  # Add spacing
                
                # Preview and link
                if rec['preview_url'] or rec['external_url']:
                    col_btn1, col_btn2 = st.columns(2, gap="small")
                    with col_btn1:
                        if rec['preview_url']:
                            st.audio(rec['preview_url'], format='audio/mp3')
                    with col_btn2:
                        if rec['external_url']:
                            st.markdown(f"[🎵 Spotify]({rec['external_url']})")
                    st.markdown("")  # Add spacing
                
                # Audio features comparison
                with st.expander("📊 Audio Features"):
                    if rec['features']:
                        features_df = pd.DataFrame({
                            'Feature': ['Energy', 'Danceability', 'Valence', 'Acousticness'],
                            'Value': [
                                rec['features']['energy'],
                                rec['features']['danceability'],
                                rec['features']['valence'],
                                rec['features']['acousticness']
                            ]
                        })
                        st.bar_chart(features_df.set_index('Feature'))
                
                st.markdown("---")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>"
    "Powered by Spotify Web API | Built with Streamlit"
    "</div>",
    unsafe_allow_html=True
)

