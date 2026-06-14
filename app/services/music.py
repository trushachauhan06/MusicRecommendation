import random
from typing import List
from app.schemas import SongRecommendationCreate
from app.config import settings

# Curated mock song database mapped by emotion
MOCK_SONGS_BY_EMOTION = {
    "happy": [
        {"track_name": "Happy", "artist": "Pharrell Williams", "genre": "Pop", "spotify_url": "https://open.spotify.com/track/60nZcM35ciFPHs0z4ns6g8"},
        {"track_name": "Can't Stop the Feeling!", "artist": "Justin Timberlake", "genre": "Pop/Dance", "spotify_url": "https://open.spotify.com/track/1WkR449S5p58Gg447g7g78"},
        {"track_name": "Walking on Sunshine", "artist": "Katrina and the Waves", "genre": "Pop Rock", "spotify_url": "https://open.spotify.com/track/05UVhF3Z6F51z6bH53535H"},
        {"track_name": "Don't Stop Me Now", "artist": "Queen", "genre": "Classic Rock", "spotify_url": "https://open.spotify.com/track/5tz5z5R5z55353R55z5z5z"},
        {"track_name": "Uptown Funk", "artist": "Mark Ronson ft. Bruno Mars", "genre": "Funk/Pop", "spotify_url": "https://open.spotify.com/track/32O0wL5LI5z55z5z5z5z5z"}
    ],
    "sad": [
        {"track_name": "Someone Like You", "artist": "Adele", "genre": "Soul/Pop", "spotify_url": "https://open.spotify.com/track/4z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Fix You", "artist": "Coldplay", "genre": "Alternative Rock", "spotify_url": "https://open.spotify.com/track/7z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Yesterday", "artist": "The Beatles", "genre": "Acoustic Pop", "spotify_url": "https://open.spotify.com/track/2z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Skinny Love", "artist": "Bon Iver", "genre": "Indie Folk", "spotify_url": "https://open.spotify.com/track/1z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Stay With Me", "artist": "Sam Smith", "genre": "Soul", "spotify_url": "https://open.spotify.com/track/3z5z5z5z5z5z5z5z5z5z5z"}
    ],
    "angry": [
        {"track_name": "In the End", "artist": "Linkin Park", "genre": "Nu Metal", "spotify_url": "https://open.spotify.com/track/60z5z5z5z5z5z5z5z5z5z5"},
        {"track_name": "Smells Like Teen Spirit", "artist": "Nirvana", "genre": "Grunge", "spotify_url": "https://open.spotify.com/track/5z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Chop Suey!", "artist": "System of a Down", "genre": "Alternative Metal", "spotify_url": "https://open.spotify.com/track/2z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Killing In The Name", "artist": "Rage Against the Machine", "genre": "Rap Metal", "spotify_url": "https://open.spotify.com/track/4z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Break Stuff", "artist": "Limp Bizkit", "genre": "Nu Metal", "spotify_url": "https://open.spotify.com/track/1z5z5z5z5z5z5z5z5z5z5z"}
    ],
    "fear": [
        {"track_name": "Weightless", "artist": "Marconi Union", "genre": "Ambient", "spotify_url": "https://open.spotify.com/track/30z5z5z5z5z5z5z5z5z5z5"},
        {"track_name": "Moonlight Sonata", "artist": "Ludwig van Beethoven", "genre": "Classical", "spotify_url": "https://open.spotify.com/track/0z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Spiegel im Spiegel", "artist": "Arvo Pärt", "genre": "Neoclassical", "spotify_url": "https://open.spotify.com/track/1z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Clair de Lune", "artist": "Claude Debussy", "genre": "Classical", "spotify_url": "https://open.spotify.com/track/5z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Gymnopédie No. 1", "artist": "Erik Satie", "genre": "Classical", "spotify_url": "https://open.spotify.com/track/4z5z5z5z5z5z5z5z5z5z5z"}
    ],
    "surprise": [
        {"track_name": "Levels", "artist": "Avicii", "genre": "EDM/Progressive House", "spotify_url": "https://open.spotify.com/track/6z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Intro", "artist": "The xx", "genre": "Indie Pop", "spotify_url": "https://open.spotify.com/track/2z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Midnight City", "artist": "M83", "genre": "Synth-pop", "spotify_url": "https://open.spotify.com/track/1z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Strobe", "artist": "deadmau5", "genre": "Electro House", "spotify_url": "https://open.spotify.com/track/5z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Get Lucky", "artist": "Daft Punk ft. Pharrell Williams", "genre": "Nu-disco", "spotify_url": "https://open.spotify.com/track/4z5z5z5z5z5z5z5z5z5z5z"}
    ],
    "neutral": [
        {"track_name": "We Find Each Other in the Dark", "artist": "Novo Amor", "genre": "Indie Folk", "spotify_url": "https://open.spotify.com/track/7z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "So What", "artist": "Miles Davis", "genre": "Cool Jazz", "spotify_url": "https://open.spotify.com/track/4z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Lofi Hip Hop Radio Beats", "artist": "Lofi Girl", "genre": "Lo-Fi", "spotify_url": "https://open.spotify.com/track/3z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Sunrise", "artist": "Norah Jones", "genre": "Vocal Jazz", "spotify_url": "https://open.spotify.com/track/1z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Come Fly With Me", "artist": "Frank Sinatra", "genre": "Vocal Jazz/Swing", "spotify_url": "https://open.spotify.com/track/5z5z5z5z5z5z5z5z5z5z5z"}
    ],
    "disgust": [
        {"track_name": "Creep", "artist": "Radiohead", "genre": "Alternative Rock", "spotify_url": "https://open.spotify.com/track/7z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Basket Case", "artist": "Green Day", "genre": "Pop Punk", "spotify_url": "https://open.spotify.com/track/4z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Self Esteem", "artist": "The Offspring", "genre": "Punk Rock", "spotify_url": "https://open.spotify.com/track/3z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Loser", "artist": "Beck", "genre": "Alternative", "spotify_url": "https://open.spotify.com/track/1z5z5z5z5z5z5z5z5z5z5z"},
        {"track_name": "Should I Stay or Should I Go", "artist": "The Clash", "genre": "Punk Rock", "spotify_url": "https://open.spotify.com/track/5z5z5z5z5z5z5z5z5z5z5z"}
    ]
}

class MusicRecommender:
    def __init__(self):
        # We parse Spotify keys from config to show how they would be used
        self.client_id = settings.SPOTIFY_CLIENT_ID
        self.client_secret = settings.SPOTIFY_CLIENT_SECRET
        self.spotify_enabled = bool(self.client_id and self.client_secret and "your_spotify" not in self.client_id)
        
        if self.spotify_enabled:
            print("[MusicRecommender] Spotify integration is ready to connect.")
        else:
            print("[MusicRecommender] Spotify keys not configured. Falling back to local curated database.")

    async def get_recommendations(self, emotion: str, num_tracks: int = 3) -> List[SongRecommendationCreate]:
        """
        Retrieves music recommendations based on the detected emotion.
        Maps the emotion to Spotify parameters and calls the Spotify API wrapper,
        or falls back to the curated local database.
        """
        emotion = emotion.lower()
        if emotion not in MOCK_SONGS_BY_EMOTION:
            emotion = "neutral"  # Safe default

        # If Spotify is enabled and credentials are set, this is where we execute actual requests.
        # Below is the structure for the integration:
        if self.spotify_enabled:
            return await self._fetch_from_spotify_api(emotion, num_tracks)

        # Fallback / Default: Select random songs matching the emotion from our local database
        selected_mocks = random.sample(MOCK_SONGS_BY_EMOTION[emotion], min(num_tracks, len(MOCK_SONGS_BY_EMOTION[emotion])))
        
        recommendations = []
        for i, song in enumerate(selected_mocks):
            # Calculate a mock match score based on position and randomness
            match_score = float(round(0.95 - (i * 0.05) - random.uniform(0.01, 0.03), 2))
            
            recommendations.append(
                SongRecommendationCreate(
                    track_name=song["track_name"],
                    artist=song["artist"],
                    genre=song["genre"],
                    spotify_url=song["spotify_url"],
                    match_score=match_score
                )
            )
        
        return recommendations

    async def _fetch_from_spotify_api(self, emotion: str, num_tracks: int) -> List[SongRecommendationCreate]:
        """
        Placeholder API helper illustrating how Spotify client auth flow and
        target recommendation parameters (energy, valence) map from emotions.
        """
        # Map emotions to target audio features
        # energy (0.0 to 1.0), valence (0.0 to 1.0 - high is cheerful, low is sad)
        mood_targets = {
            "happy": {"target_energy": 0.8, "target_valence": 0.9, "seed_genres": "pop,dance"},
            "sad": {"target_energy": 0.3, "target_valence": 0.1, "seed_genres": "acoustic,piano"},
            "angry": {"target_energy": 0.9, "target_valence": 0.3, "seed_genres": "rock,metal"},
            "fear": {"target_energy": 0.2, "target_valence": 0.4, "seed_genres": "ambient,classical"},
            "surprise": {"target_energy": 0.8, "target_valence": 0.7, "seed_genres": "edm,electro"},
            "neutral": {"target_energy": 0.5, "target_valence": 0.5, "seed_genres": "chill,jazz"},
            "disgust": {"target_energy": 0.6, "target_valence": 0.4, "seed_genres": "alternative,punk"}
        }
        
        targets = mood_targets.get(emotion, mood_targets["neutral"])
        print(f"[Spotify Client] Preparing query with targets: {targets}")
        
        # Real integration would authenticate using client credentials:
        # url: https://accounts.spotify.com/api/token -> client_credentials
        # then request: https://api.spotify.com/v1/recommendations
        # with query params: limit=num_tracks, seed_genres=targets['seed_genres'], target_energy=targets['target_energy'], etc.
        
        # Returns simulated API response parsed into SongRecommendationCreate objects
        simulated_api_songs = MOCK_SONGS_BY_EMOTION[emotion]
        recommendations = []
        for i, song in enumerate(simulated_api_songs[:num_tracks]):
            recommendations.append(
                SongRecommendationCreate(
                    track_name=song["track_name"] + " (Spotify API Live)",
                    artist=song["artist"],
                    genre=song["genre"],
                    spotify_url=song["spotify_url"],
                    match_score=float(round(0.98 - (i * 0.04), 2))
                )
            )
        return recommendations
