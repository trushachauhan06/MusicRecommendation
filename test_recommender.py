import asyncio
import os
import numpy as np
from PIL import Image
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import engine, Base, async_session
from app.models import User, EmotionLog, SongRecommendation
from app.schemas import UserCreate, EmotionLogCreate, SongRecommendationCreate
import app.crud as crud
from app.services.emotion import EmotionDetector
from app.services.music import MusicRecommender

async def run_pipeline():
    print("=" * 60)
    print("STARTING EMOTION-BASED MUSIC RECOMMENDER PIPELINE VERIFICATION")
    print("=" * 60)

    # 1. Initialize Database Tables
    print("\n[Step 1] Initializing SQLite database tables...")
    async with engine.begin() as conn:
        # Create all tables defined in models.py
        await conn.run_sync(Base.metadata.create_all)
    print("Database tables initialized successfully.")

    # 2. Setup Dummy User
    print("\n[Step 2] Setting up user account...")
    async with async_session() as session:
        email = "user@example.com"
        db_user = await crud.get_user_by_email(session, email)
        if not db_user:
            user_in = UserCreate(email=email, password="MySecurePassword123!")
            db_user = await crud.create_user(session, user_in)
            await session.commit()
            print(f"Created new user: {email} (ID: {db_user.id})")
        else:
            print(f"User already exists: {email} (ID: {db_user.id})")
        user_id = db_user.id

    # 3. Generate a Dummy Face Image
    print("\n[Step 3] Generating a dummy grayscale facial image for detection...")
    dummy_image_path = "dummy_face.png"
    # Create a simple 48x48 random grayscale image (similar to FER-2013 data)
    random_pixels = np.random.randint(0, 255, (48, 48, 1), dtype=np.uint8)
    image = Image.fromarray(random_pixels.squeeze(), mode="L")
    image.save(dummy_image_path)
    print(f"Saved dummy facial image to '{dummy_image_path}'")

    # 4. Predict Emotion via PyTorch Model
    print("\n[Step 4] Running PyTorch Emotion Recognition on dummy face...")
    detector = EmotionDetector(model_path="models/emotion_model.pth")
    detected_emotion, confidence = detector.predict_emotion(dummy_image_path)
    print(f"Prediction Result: Emotion = '{detected_emotion}', Confidence = {confidence:.4f}")

    # Clean up dummy image
    if os.path.exists(dummy_image_path):
        os.remove(dummy_image_path)
        print("Cleaned up dummy facial image.")

    # 5. Fetch Music Recommendations
    print("\n[Step 5] Fetching music recommendations from engine...")
    recommender = MusicRecommender()
    recommendations = await recommender.get_recommendations(detected_emotion, num_tracks=3)
    print(f"Retrieved {len(recommendations)} recommendations for mood '{detected_emotion}':")
    for r in recommendations:
        print(f" - '{r.track_name}' by {r.artist} [{r.genre}] (Match Score: {r.match_score})")

    # 6. Log results in Database
    print("\n[Step 6] Logging emotion logs and recommended tracks to SQLite...")
    async with async_session() as session:
        # Create Emotion Log entry
        log_in = EmotionLogCreate(detected_emotion=detected_emotion, confidence=confidence)
        db_log = await crud.create_emotion_log(session, user_id, log_in)
        
        # Create Song Recommendation entries linked to the log
        for rec in recommendations:
            await crud.create_song_recommendation(session, db_log.id, rec)
        
        await session.commit()
        print(f"Log ID {db_log.id} and recommendations successfully saved to database.")

    # 7. Query User History to Verify
    print("\n[Step 7] Querying user history to verify data persistence...")
    async with async_session() as session:
        history = await crud.get_user_recommendation_history(session, user_id)
        print(f"Total emotion logs found for User ID {user_id}: {len(history)}")
        
        # Display most recent log
        if history:
            latest_log = history[0]
            print(f"\nLATEST LOG DETAILS (ID: {latest_log.id}):")
            print(f" - Timestamp: {latest_log.timestamp}")
            print(f" - Detected Emotion: '{latest_log.detected_emotion}' (Confidence: {latest_log.confidence:.4f})")
            print(" - Saved Recommendations:")
            for rec in latest_log.recommendations:
                print(f"   * '{rec.track_name}' by {rec.artist} (Match Score: {rec.match_score}) | URL: {rec.spotify_url}")

    print("\n" + "=" * 60)
    print("VERIFICATION COMPLETED SUCCESSFULLY")
    print("=" * 60)

if __name__ == "__main__":
    # Run async pipeline
    asyncio.run(run_pipeline())
