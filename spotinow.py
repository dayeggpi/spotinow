import spotipy
from spotipy.oauth2 import SpotifyOAuth
import time
import sys

# You will get these credentials from the Spotify Developer Dashboard
CLIENT_ID = 'your_client_id'
CLIENT_SECRET = 'your_client_secret'
REDIRECT_URI = 'http://127.0.0.1:8080/' # This must match exactly what you put in the dashboard

# Authenticate with the required permission scope to read what you are playing
scope = "user-read-playback-state"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=scope
))

def get_current_playing_text():
    # Fetch the currently playing track
    current_playback = sp.current_playback()

    # Check if something is playing and the 'item' (track) data exists
    if current_playback is not None and current_playback.get('is_playing') and current_playback.get('item'):
        # Extract artist, title, elapsed time, and total duration (all in milliseconds)
        artist = current_playback['item']['artists'][0]['name']
        title = current_playback['item']['name']
        progress_ms = current_playback['progress_ms']
        duration_ms = current_playback['item']['duration_ms']
        
        # Convert elapsed milliseconds to minutes and seconds
        elapsed_seconds = progress_ms // 1000
        elapsed_minutes = elapsed_seconds // 60
        elapsed_secs = elapsed_seconds % 60
        
        # Convert total duration milliseconds to minutes and seconds
        total_seconds = duration_ms // 1000
        total_minutes = total_seconds // 60
        total_secs = total_seconds % 60
        
        # Format the output as MM:SS/MM:SS
        time_formatted = f"{elapsed_minutes:02d}:{elapsed_secs:02d}/{total_minutes:02d}:{total_secs:02d}"
        
        return f"{artist} - {title} ({time_formatted})"
    else:
        return "Nothing is currently playing on Spotify."

if __name__ == "__main__":
    print("Starting Spotify tracker... (Press Ctrl+C to stop)")
    try:
        while True:
            current_text = get_current_playing_text()
            
            # \r overwrites the current line in the terminal
            sys.stdout.write(f"\r{current_text:<60}") 
            sys.stdout.flush()
            
            # Wait 5 seconds before asking Spotify again
            time.sleep(5) 
            
    except KeyboardInterrupt:
        print("\nTracker stopped.")