# Emotion-Based Music Recommender System (Backend Core)

This is the backend core for the **Emotion-Based Music Recommender System**, completed up to 45% (pure backend core without HTTP routers or frontend).

It features:
1. **PyTorch Convolutional Neural Network (CNN)** for classifying emotions from facial images (Angry, Disgust, Fear, Happy, Sad, Surprise, Neutral).
2. **Music Recommendation Engine** that maps emotions to target music genres, valence, energy levels, and Spotify URLs, with a mock database and live Spotify client structure.
3. **Database Layer (SQLAlchemy Async + SQLite)** to store user registrations, emotion log captures, and recommendation logs.

---

## File Structure

```
ml_project/
├── app/
│   ├── __init__.py
│   ├── config.py              # Configuration manager using Pydantic Settings
│   ├── database.py            # SQLite async database setup with SQLAlchemy 2.0
│   ├── models.py              # ORM Database Models (User, EmotionLog, SongRecommendation)
│   ├── schemas.py             # Data validation & response modeling using Pydantic
│   ├── auth.py                # Security (Password hashing, JWT generation/decoding)
│   ├── crud.py                # Asynchronous Database CRUD logic
│   └── services/
│       ├── __init__.py
│       ├── emotion.py         # PyTorch CNN model setup and inference
│       └── music.py           # Recommender mapping & Spotify API client skeleton
├── .env                       # Environment configuration secrets
├── requirements.txt           # Main python dependencies (PyTorch, SQLAlchemy, etc.)
├── test_recommender.py        # End-to-end local validation script
└── README.md                  # This file
```

---

## Getting Started

### Prerequisites
- Python 3.8 or higher is recommended.

### Installation
1. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Verification Script
To test the entire pipeline (initializing database, creating a user, generating dummy image, running PyTorch inference, generating recommendations, and logging results):
```bash
python test_recommender.py
```

### Spotify Live Integration (Optional)
If you want to configure real Spotify credentials in the future:
1. Open the `.env` file.
2. Replace `your_spotify_client_id_here` and `your_spotify_client_secret_here` with your real Spotify developer dashboard keys.
3. The recommendation service will automatically detect the presence of keys and switch to the Spotify client interface block.
