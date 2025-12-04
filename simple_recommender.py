"""
Simplified Music Recommendation System
Uses Spotify's audio features API - no model training needed!
"""

import json
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class SimpleMusicRecommender:
    """Simple recommendation system using Spotify's audio features."""
    
    def __init__(self, client_id, client_secret):
        """Initialize with Spotify API credentials."""
        credentials_manager = SpotifyClientCredentials(
            client_id=client_id,
            client_secret=client_secret
        )
        self.spotify = spotipy.Spotify(client_credentials_manager=credentials_manager)
        
        # Audio features to use for recommendations
        self.feature_cols = [
            'acousticness', 'danceability', 'energy', 'instrumentalness',
            'liveness', 'loudness', 'speechiness', 'tempo', 'valence'
        ]
    
    def search_track(self, query):
        """Search for a track by name."""
        results = self.spotify.search(q=query, type='track', limit=10)
        tracks = []
        
        for track in results['tracks']['items']:
            tracks.append({
                'id': track['id'],
                'name': track['name'],
                'artist': track['artists'][0]['name'],
                'preview_url': track['preview_url'],
                'external_url': track['external_urls']['spotify'],
                'album': track['album']['name'],
                'album_art': track['album']['images'][0]['url'] if track['album']['images'] else None
            })
        
        return tracks
    
    def get_audio_features(self, track_id):
        """Get audio features for a track."""
        try:
            features = self.spotify.audio_features([track_id])[0]
            if features:
                return {
                    'acousticness': features['acousticness'],
                    'danceability': features['danceability'],
                    'energy': features['energy'],
                    'instrumentalness': features['instrumentalness'],
                    'liveness': features['liveness'],
                    'loudness': (features['loudness'] + 60) / 60,  # Normalize to 0-1
                    'speechiness': features['speechiness'],
                    'tempo': features['tempo'] / 200,  # Normalize tempo (assuming max ~200 BPM)
                    'valence': features['valence']
                }
        except Exception as e:
            print(f"Error getting features: {e}")
        return None
    
    def get_recommendations_by_features(self, track_id, num_recommendations=10):
        """Get recommendations based on audio features similarity."""
        # Get features of the seed track
        seed_features = self.get_audio_features(track_id)
        if not seed_features:
            return []
        
        # Get Spotify's recommendations
        try:
            recommendations = self.spotify.recommendations(
                seed_tracks=[track_id],
                limit=num_recommendations * 2  # Get more to filter
            )
        except Exception as e:
            print(f"Error getting recommendations: {e}")
            return []
        
        # Get features for all recommended tracks
        rec_tracks = []
        for track in recommendations['tracks']:
            track_id_rec = track['id']
            features = self.get_audio_features(track_id_rec)
            
            if features:
                # Calculate similarity using cosine similarity
                seed_vector = np.array([seed_features[col] for col in self.feature_cols]).reshape(1, -1)
                rec_vector = np.array([features[col] for col in self.feature_cols]).reshape(1, -1)
                similarity = cosine_similarity(seed_vector, rec_vector)[0][0]
                
                rec_tracks.append({
                    'id': track_id_rec,
                    'name': track['name'],
                    'artist': track['artists'][0]['name'],
                    'preview_url': track['preview_url'],
                    'external_url': track['external_urls']['spotify'],
                    'album': track['album']['name'],
                    'album_art': track['album']['images'][0]['url'] if track['album']['images'] else None,
                    'similarity': float(similarity),
                    'features': features
                })
        
        # Sort by similarity and return top N
        rec_tracks.sort(key=lambda x: x['similarity'], reverse=True)
        return rec_tracks[:num_recommendations]
    
    def get_track_info(self, track_id):
        """Get full track information."""
        try:
            track = self.spotify.track(track_id)
            features = self.get_audio_features(track_id)
            
            return {
                'id': track['id'],
                'name': track['name'],
                'artist': track['artists'][0]['name'],
                'preview_url': track['preview_url'],
                'external_url': track['external_urls']['spotify'],
                'album': track['album']['name'],
                'album_art': track['album']['images'][0]['url'] if track['album']['images'] else None,
                'features': features
            }
        except Exception as e:
            print(f"Error getting track info: {e}")
            return None


def load_api_keys():
    """Load API keys from file."""
    try:
        with open('data/apikeys/.apikeys.json', 'r') as f:
            keys = json.load(f)
        return keys['clientId'], keys['clientSecret']
    except Exception as e:
        print(f"Error loading API keys: {e}")
        return None, None


if __name__ == "__main__":
    # Test the recommender
    client_id, client_secret = load_api_keys()
    
    if not client_id or not client_secret:
        print("Error: Could not load API keys!")
        exit(1)
    
    recommender = SimpleMusicRecommender(client_id, client_secret)
    
    # Test search
    print("Searching for 'Heat Waves'...")
    tracks = recommender.search_track("Heat Waves")
    if tracks:
        print(f"Found: {tracks[0]['name']} by {tracks[0]['artist']}")
        
        # Get recommendations
        print("\nGetting recommendations...")
        recommendations = recommender.get_recommendations_by_features(tracks[0]['id'], num_recommendations=5)
        
        print(f"\nTop {len(recommendations)} Recommendations:")
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec['name']} by {rec['artist']} (Similarity: {rec['similarity']:.3f})")
    else:
        print("No tracks found!")

