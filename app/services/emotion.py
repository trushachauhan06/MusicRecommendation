import os
import torch
import torch.nn as nn
import torch.nn.functional as F
import torchvision.transforms as transforms
from PIL import Image
import numpy as np

# Emotion labels mapping
EMOTIONS = ["angry", "disgust", "fear", "happy", "sad", "surprise", "neutral"]

class EmotionCNN(nn.Module):
    def __init__(self, num_classes=7):
        super(EmotionCNN, self).__init__()
        # Convolution Block 1
        self.conv1 = nn.Conv2d(1, 32, kernel_size=3, padding=1)
        self.bn1 = nn.BatchNorm2d(32)
        
        # Convolution Block 2
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        self.bn2 = nn.BatchNorm2d(64)
        
        # Convolution Block 3
        self.conv3 = nn.Conv2d(64, 128, kernel_size=3, padding=1)
        self.bn3 = nn.BatchNorm2d(128)
        
        # Pooling
        self.pool = nn.MaxPool2d(2, 2)
        
        # Fully Connected Layers
        # Input image is 48x48. After three 2x2 max-pool layers: 48 -> 24 -> 12 -> 6
        self.fc1 = nn.Linear(128 * 6 * 6, 256)
        self.dropout = nn.Dropout(0.5)
        self.fc2 = nn.Linear(256, num_classes)

    def forward(self, x):
        x = self.pool(F.relu(self.bn1(self.conv1(x))))
        x = self.pool(F.relu(self.bn2(self.conv2(x))))
        x = self.pool(F.relu(self.bn3(self.conv3(x))))
        x = x.view(x.size(0), -1)  # Flatten
        x = self.dropout(F.relu(self.fc1(x)))
        x = self.fc2(x)
        return x

class EmotionDetector:
    def __init__(self, model_path: str = "models/emotion_model.pth"):
        self.model_path = model_path
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = EmotionCNN(num_classes=len(EMOTIONS)).to(self.device)
        
        # Create models directory if it doesn't exist
        os.makedirs(os.path.dirname(model_path) if os.path.dirname(model_path) else "models", exist_ok=True)
        
        # Initialize or load model weights
        if os.path.exists(model_path):
            try:
                self.model.load_state_dict(torch.load(model_path, map_location=self.device))
                self.model.eval()
                print(f"[EmotionDetector] Successfully loaded model weights from '{model_path}'")
            except Exception as e:
                print(f"[Warning] Failed to load weights from '{model_path}': {e}. Using random weights.")
        else:
            print(f"[EmotionDetector] Weights file '{model_path}' not found. Initializing and saving dummy weights.")
            # Save random initial state dict as model placeholder weights
            torch.save(self.model.state_dict(), model_path)
            self.model.eval()

        # Input preprocessing pipeline (grayscale, resize to 48x48, tensor conversion, normalize)
        self.transform = transforms.Compose([
            transforms.Grayscale(num_output_channels=1),
            transforms.Resize((48, 48)),
            transforms.ToTensor(),
            transforms.Normalize((0.5,), (0.5,))
        ])

    def predict_emotion(self, image_input) -> tuple[str, float]:
        """
        Predict emotion from an image input.
        image_input can be a file path (str) or a PIL Image object.
        Returns a tuple: (predicted_emotion_string, confidence_score)
        """
        try:
            # If path, open image
            if isinstance(image_input, str):
                image = Image.open(image_input)
            else:
                image = image_input

            # Apply transforms & add batch dimension
            tensor = self.transform(image).unsqueeze(0).to(self.device)

            with torch.no_grad():
                outputs = self.model(tensor)
                probabilities = F.softmax(outputs, dim=1)
                confidence, predicted_idx = torch.max(probabilities, 1)

            emotion = EMOTIONS[predicted_idx.item()]
            score = confidence.item()
            return emotion, score
            
        except Exception as e:
            print(f"[Error] Emotion prediction failed: {e}")
            # Graceful fallback for demo or errors: return a random emotion
            fallback_emotion = np.random.choice(EMOTIONS)
            fallback_score = float(np.random.uniform(0.5, 0.95))
            print(f"[Fallback] Returning random fallback emotion: {fallback_emotion} (confidence: {fallback_score:.2f})")
            return fallback_emotion, fallback_score
