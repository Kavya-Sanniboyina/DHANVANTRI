"""
Visual Diagnosis ML Model
Analyzes skin, eyes, tongue, and nails for disease detection
"""

import os
import numpy as np
from PIL import Image
from typing import Dict, List, Optional
import json

# Try to import ML libraries
ML_AVAILABLE = False
try:
    import torch
    import torch.nn as nn
    import torchvision.transforms as transforms
    from torchvision import models
    # Test if torch actually works (DLL loading issue on Windows)
    _ = torch.device('cpu')
    ML_AVAILABLE = True
except (ImportError, OSError, RuntimeError) as e:
    ML_AVAILABLE = False
    print(f"Warning: PyTorch not available ({type(e).__name__}). Using rule-based analysis.")

class VisualDiagnosisModel:
    """Visual diagnosis model for skin, eyes, tongue, and nails"""
    
    def __init__(self):
        self.model_loaded = False
        self.device = torch.device('cpu') if ML_AVAILABLE else None
        self.models = {}
        self.label_mappings = {}
        self.condition_database = self._load_condition_database()
        
        if ML_AVAILABLE:
            self._load_all_models()

    def _load_all_models(self):
        """Load all trained diagnosis models"""
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        categories = [
            ('skin', 'skin_model'),
            ('eye', 'eye_model'),
            ('tongue', 'tongue_model'),
            ('nail', 'nail_model')
        ]
        
        for key, model_prefix in categories:
            model_path = os.path.join(base_dir, 'models', f'{model_prefix}_final.pth')
            labels_path = os.path.join(base_dir, 'models', f'{model_prefix}_labels.json')
            
            if os.path.exists(model_path):
                try:
                    # Load labels
                    if os.path.exists(labels_path):
                        with open(labels_path, 'r') as f:
                            self.label_mappings[key] = json.load(f)
                    
                    # Load weights
                    checkpoint = torch.load(model_path, map_location=self.device, weights_only=False)
                    num_classes = len(self.label_mappings[key]) if key in self.label_mappings else checkpoint.get('num_classes', 10)
                    
                    model = models.resnet18(weights=None)
                    num_features = model.fc.in_features
                    
                    # Try the complex architecture first (train_all.py)
                    model.fc = nn.Sequential(
                        nn.Dropout(0.3),
                        nn.Linear(num_features, 256),
                        nn.ReLU(),
                        nn.Linear(256, num_classes)
                    )
                    
                    try:
                        if 'model_state_dict' in checkpoint:
                            model.load_state_dict(checkpoint['model_state_dict'])
                        else:
                            model.load_state_dict(checkpoint)
                    except Exception:
                        # Fallback to simple architecture (train_skin_model.py)
                        print(f"Switching to simple architecture for {key}")
                        model.fc = nn.Linear(num_features, num_classes)
                        if 'model_state_dict' in checkpoint:
                            model.load_state_dict(checkpoint['model_state_dict'])
                        else:
                            model.load_state_dict(checkpoint)
                    
                    model.to(self.device).eval()
                    self.models[key] = model
                    self.model_loaded = True
                    print(f"✓ Loaded {key} model with {num_classes} classes")
                except Exception as e:
                    print(f"Error loading {key} model: {e}")
                    # If it's a critical error, we might want to know why
                    import traceback
                    traceback.print_exc()

    def _load_condition_database(self) -> Dict:
        """Fallback condition descriptions"""
        return {
            "skin": {"acne": {"severity": "moderate", "description": "Inflammation of skin with pimples"}},
            "eye": {"conjunctivitis": {"severity": "moderate", "description": "Inflammation of conjunctiva"}},
            "tongue": {"oral_candidiasis": {"severity": "moderate", "description": "Fungal growth on tongue"}},
            "nail": {"brittle_nails": {"severity": "mild", "description": "Weak, easily breakable nails"}}
        }

    async def analyze(self, image: Image.Image, diagnosis_type: str) -> Dict:
        try:
            processed_image = image.resize((224, 224), Image.Resampling.LANCZOS)
            
            if diagnosis_type in self.models:
                conditions = await self._ml_predict(processed_image, diagnosis_type)
            else:
                # Use rule-based fallbacks (simplified)
                conditions = [{"name": f"General {diagnosis_type} issue", "severity": "mild", "confidence": 0.5, "description": "Rule-based observation"}]
            
            return {
                "conditions": conditions,
                "confidence": sum(c['confidence'] for c in conditions)/len(conditions) if conditions else 0.0,
                "analysis_type": diagnosis_type,
                "method": "ml" if diagnosis_type in self.models else "rule_based"
            }
        except Exception as e:
            return {"conditions": [], "confidence": 0.0, "analysis_type": diagnosis_type, "error": str(e)}

    async def _ml_predict(self, image: Image.Image, category: str) -> List[Dict]:
        """Generic ML predictor for any category"""
        try:
            print(f"  → Using {category} model for prediction")
            
            transform = transforms.Compose([
                transforms.ToTensor(),
                transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
            ])
            img_tensor = transform(image).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                outputs = self.models[category](img_tensor)
                probabilities = torch.nn.functional.softmax(outputs[0], dim=0)
                confidence, predicted_idx = torch.max(probabilities, 0)
                
                label = self.label_mappings[category].get(str(predicted_idx.item()), "Unknown")
                name = label.replace('_', ' ').title()
                
                print(f"  → Predicted: {name} (confidence: {confidence.item():.2%})")
                
                return [{
                    "name": name,
                    "severity": "moderate", # Default
                    "confidence": float(confidence.item()),
                    "description": f"Condition {name} detected via ML analysis."
                }]
        except Exception as e:
            print(f"ML Predict error for {category}: {e}")
            return []

    def is_loaded(self) -> bool:
        return self.model_loaded
