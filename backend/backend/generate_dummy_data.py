"""
Dummy Data Generator
Generates synthetic medical images for testing the training pipeline.
DO NOT use these models for real medical diagnosis.
"""

from PIL import Image, ImageDraw, ImageFont
import os
import random
from pathlib import Path

def create_synthetic_image(path, label, color_base):
    img = Image.new('RGB', (224, 224), color=color_base)
    d = ImageDraw.Draw(img)
    
    # Add some random noise/shapes
    for _ in range(10):
        x = random.randint(0, 200)
        y = random.randint(0, 200)
        w = random.randint(10, 50)
        h = random.randint(10, 50)
        fill = (
            min(255, color_base[0] + random.randint(-30, 30)),
            min(255, color_base[1] + random.randint(-30, 30)),
            min(255, color_base[2] + random.randint(-30, 30))
        )
        d.ellipse([x, y, x+w, y+h], fill=fill)
    
    # Add Text (optional, models might learn this instead of features, but good for debug)
    # d.text((10,10), label, fill=(0,0,0))
    
    img.save(path)

def generate_data():
    base_data = Path('data')
    
    structure = {
        'skin_images': {
            'Acne': (255, 200, 200),     # Reddish
            'Melanoma': (100, 80, 60),   # Dark brown
            'Eczema': (255, 220, 200),   # Pinkish
            'Healthy': (255, 224, 189)   # Skin tone
        },
        'eye_images': {
            'Conjunctivitis': (255, 200, 200), # Red
            'Jaundice': (255, 255, 200),       # Yellow
            'Healthy': (255, 255, 255)         # White
        },
        'tongue': {
            'White_Coating': (240, 240, 240), # White
            'Red_Tongue': (255, 100, 100),    # Red
            'Healthy': (255, 150, 150)        # Pink
        },
        'nail_images': {
            'Fungus': (240, 240, 200),        # Yellowish
            'Healthy': (255, 200, 200)        # Pink
        }
    }
    
    print("🎨 Generating synthetic training data...")
    
    for folder, diseases in structure.items():
        folder_path = base_data / folder
        folder_path.mkdir(parents=True, exist_ok=True)
        
        for disease, color in diseases.items():
            disease_path = folder_path / disease
            disease_path.mkdir(exist_ok=True)
            
            # Create 10 images per class
            for i in range(10):
                img_path = disease_path / f"synthetic_{i}.jpg"
                if not img_path.exists():
                    create_synthetic_image(img_path, disease, color)
    
    print("✅ Synthetic data generated! You can now run training.")

if __name__ == "__main__":
    generate_data()
