"""
Medicine Scanner ML Model
Identifies medicines from package images using trained CNN model and OCR
"""

import os
import numpy as np
from PIL import Image
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
from typing import Dict, Optional, List
import re
import json
import shutil
import difflib

# If Tesseract is installed but not on PATH, set it explicitly via env or common paths.
_tesseract_cmd = os.environ.get("TESSERACT_CMD")

# Common Windows installation paths for Tesseract
_common_windows_paths = [
    r"C:\Program Files\Tesseract-OCR\tesseract.exe",
    r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    os.path.expanduser(r"~\AppData\Local\Tesseract-OCR\tesseract.exe")
]

if not _tesseract_cmd:
    for path in _common_windows_paths:
        if os.path.exists(path):
            _tesseract_cmd = path
            break

if _tesseract_cmd:
    try:
        pytesseract.pytesseract.tesseract_cmd = _tesseract_cmd
    except Exception:
        pass

# Try to import ML libraries
ML_AVAILABLE = False
try:
    import torch
    import torchvision.transforms as transforms
    from torchvision import models
    # Test if torch actually works (DLL loading issue on Windows)
    _ = torch.device('cpu')
    ML_AVAILABLE = True
except (ImportError, OSError, RuntimeError) as e:
    ML_AVAILABLE = False
    print(f"Warning: PyTorch not available ({type(e).__name__}). Using OCR-only mode.")
    print(f"Error details: {str(e)}")
    print("To fix: Install Visual C++ Redistributables or reinstall PyTorch")


class MedicineScannerModel:
    """Medicine identification model using trained CNN and OCR"""
    
    def __init__(self):
        self.model_loaded = False
        self.model = None
        self.device = None
        self.label_mapping = {}
        self.medicine_database = self._load_medicine_database()
        self.ocr_available = self._check_ocr_available()
        self.last_ocr_error: Optional[str] = None
        
        # Try to load ML model if available
        if ML_AVAILABLE:
            try:
                self.device = torch.device('cpu')
                print(f"MedicineScannerModel forcing device: {self.device}")
                self._load_model()
            except Exception as e:
                print(f"Could not load ML model: {e}. Using OCR-only mode.")
                self.model_loaded = False
                self.model = None

    def _check_ocr_available(self) -> bool:
        """Check whether Tesseract OCR is available on this machine."""
        # 1) If user configured a direct path, it must exist
        cmd = getattr(pytesseract.pytesseract, "tesseract_cmd", None)
        print(f"DEBUG: Checking Tesseract at: {cmd}")
        if cmd and isinstance(cmd, str) and cmd.strip():
            if os.path.exists(cmd):
                print(f"✓ Tesseract found at: {cmd}")
                return True
            print(f"FAILED: TESSERACT_CMD is set but does not exist: {cmd}")
            # Try to search common paths if configured one fails
        
        # 2) Search common paths if not found
        for path in _common_windows_paths:
            if os.path.exists(path):
                pytesseract.pytesseract.tesseract_cmd = path
                print(f"✓ Tesseract found in common path: {path}")
                return True

        # 3) Otherwise, require it on PATH
        if shutil.which("tesseract") is not None:
            print("✓ Tesseract found on system PATH")
            return True

        print("CRITICAL: Tesseract NOT found. OCR features will be disabled.")
        print("To fix: Install Tesseract-OCR and set TESSERACT_CMD in .env")
        return False
    
    def _load_medicine_database(self) -> Dict:
        """Load medicine database for matching"""
        # This would typically load from a database or JSON file
        # For now, return a sample database
        return {
            "paracetamol": {
                "name": "Paracetamol",
                "category": "Pain & Fever",
                "uses": "Fever, headache, body pain",
                "common_names": ["paracetamol", "acetaminophen", "tylenol", "crocin", "dolo", "p-650", "calpol", "panadol", "fevadol"]
            },
            "ibuprofen": {
                "name": "Ibuprofen",
                "category": "NSAID (Pain/Inflammation)",
                "uses": "Swelling, muscle pain, arthritis, fever",
                "common_names": ["ibuprofen", "advil", "motrin", "brufen", "combiflam", "flexon", "nurofen"]
            },
            "amoxicillin": {
                "name": "Amoxicillin",
                "category": "Antibiotic",
                "uses": "Bacterial infections of ear, nose, throat",
                "common_names": ["amoxicillin", "amoxil", "mox", "novamox", "augumentin", "clavum"]
            },
            "citrigen": {
                "name": "Citrigen",
                "category": "Allergy Relief",
                "uses": "Common cold, allergies, sneezing",
                "common_names": ["citrigen", "cetirizine", "okacet", "zecet", "alerid", "zyrtec"]
            },
            "claritin": {
                "name": "Claritin",
                "category": "Antihistamine",
                "uses": "Seasonal allergies, hay fever",
                "common_names": ["claritin", "loratadine", "lorfast"]
            },
            "saridon": {
                "name": "Saridon",
                "category": "Pain & Headache",
                "uses": "Severe headache, toothache, body pain",
                "common_names": ["saridon", "anacin", "dart"]
            },
            "digene": {
                "name": "Digene",
                "category": "Antacid & Gastric",
                "uses": "Acidity, gas, indigestion, heart burn",
                "common_names": ["digene", "gelusil", "eno", "pantopazole", "pan-d", "pantocid", "omiz", "nexium", "ganaton", "pantin", "pantop"]
            },
            "vicks": {
                "name": "Vicks Vaporub",
                "category": "Cold & Congestion",
                "uses": "Cough, cold, chest congestion, headache",
                "common_names": ["vicks", "vaporub", "amrutanjan", "zandu balm", "iodex", "tiger balm"]
            },
            "strepsils": {
                "name": "Strepsils",
                "category": "Throat Care",
                "uses": "Sore throat, cough, throat irritation",
                "common_names": ["strepsils", "koflet", "alex", "cofsils", "vicks lozenges"]
            },
            "aspirin": {
                "name": "Aspirin",
                "category": "Cardiac / Pain",
                "uses": "Heart health, pain, inflammation, blood thinner",
                "common_names": ["aspirin", "ecosprin", "disprin", "bayer", "lowplat"]
            },
            "metformin": {
                "name": "Metformin",
                "category": "Diabetes Management",
                "uses": "Type 2 diabetes, high blood sugar",
                "common_names": ["metformin", "glycomet", "glyciphage", "janumet", "galvus", "obimet"]
            },
            "benadryl": {
                "name": "Benadryl",
                "category": "Cough & Allergy",
                "uses": "Dry cough, sneezing, runny nose, allergy",
                "common_names": ["benadryl", "diphenhydramine", "phensedyl", "grilinctus", "ascoril", "tussq"]
            },
            "volini": {
                "name": "Volini",
                "category": "Muscle Pain Relief",
                "uses": "Back pain, joint pain, sprain, neck pain",
                "common_names": ["volini", "moov", "fast relief", "diclofenac", "omnigel"]
            },
            "limcee": {
                "name": "Limcee",
                "category": "Vitamin Supplement",
                "uses": "Vitamin C deficiency, immunity",
                "common_names": ["limcee", "celin", "sukcee", "vitamin c"]
            },
            "shelcal": {
                "name": "Shelcal",
                "category": "Calcium Supplement",
                "uses": "Bone health, calcium deficiency",
                "common_names": ["shelcal", "cipcal", "ostocalcium", "calcium tablet"]
            },
            "megatin": {
                "name": "Megatin",
                "category": "Multivitamin & Energy",
                "uses": "Nutritional deficiencies, physical fatigue, stress",
                "common_names": ["megatin", "megaton", "megatin softgel", "multivitamin capsule", "energy supplement"]
            },
            "pan-d": {
                "name": "Pan-D",
                "category": "Antacid / Anti-emetic",
                "uses": "Acidity, gas, nausea, vomiting, stomach ulcer",
                "common_names": ["pan-d", "pantop-d", "pantop-dsr", "pan-dsr", "domperidone", "pantoprazole d"]
            },
            "zinetac": {
                "name": "Zinetac",
                "category": "H2 Blocker (Acidity)",
                "uses": "Acid reflux, heart burn, stomach acid",
                "common_names": ["zinetac", "ranitidine", "aciloc", "histac"]
            },
            "crocin": {
                "name": "Crocin",
                "category": "Pain & Fever",
                "uses": "Fever, headache, cold symptoms",
                "common_names": ["crocin", "metacin", "p-500", "p-650", "paracetamol"]
            },
            "zincovit": {
                "name": "Zincovit",
                "category": "Multivitamin & Mineral",
                "uses": "Immunity, nutritional supplement, recovery",
                "common_names": ["zincovit", "zinconia", "vitomin", "multivitamin tablet"]
            },
            "combiflam": {
                "name": "Combiflam",
                "category": "Pain / Anti-inflammatory",
                "uses": "Muscle pain, joint pain, dental pain",
                "common_names": ["combiflam", "ibugesic plus", "flexon"]
            },
            "becosules": {
                "name": "Becosules",
                "category": "Vitamin B-Complex",
                "uses": "Mouth ulcers, energy booster, vitamin deficiency",
                "common_names": ["becosules", "bevon", "b-complex", "polybion"]
            },
            "dolo": {
                "name": "Dolo 650",
                "category": "Antipyretic / Pain",
                "uses": "Fever control, body ache, severe cold",
                "common_names": ["dolo", "dolo 650", "dolo650", "calpol 650"]
            },
            "vicks_action_500": {
                "name": "Vicks Action 500",
                "category": "Cold & Relief",
                "uses": "Common cold, cough, headache",
                "common_names": ["vicks action", "vicks action 500", "action 500"]
            },
            "azithromycin": {
                "name": "Azithromycin",
                "category": "Antibiotic",
                "uses": "Respiratory infections, skin infections",
                "common_names": ["azithromycin", "azithral", "zee", "azee"]
            },
            "telma": {
                "name": "Telma (Telmisartan)",
                "category": "Blood Pressure",
                "uses": "High blood pressure, heart health",
                "common_names": ["telma", "telmisartan", "telmikind", "telsar"]
            },
            "neurobion": {
                "name": "Neurobion",
                "category": "B-Complex Vitamin",
                "uses": "Nerve health, numbness, weakness",
                "common_names": ["neurobion", "neurobion forte", "b-complex"]
            },
            "pantop": {
                "name": "Pantop (Pantoprazole)",
                "category": "Antacid",
                "uses": "Stomach acid, reflux, ulcers",
                "common_names": ["pantop", "pantoprazole", "pantocid", "pan 40"]
            },
            "allegra": {
                "name": "Allegra",
                "category": "Antihistamine",
                "uses": "Allergies, sneezing, watery eyes",
                "common_names": ["allegra", "fexofenadine", "allegix"]
            },
            "metrozyl": {
                "name": "Metrozyl",
                "category": "Anti-infective",
                "uses": "Stomach infections, loose motion, dental infections",
                "common_names": ["metrozyl", "metrogyl", "flagyl", "metronidazole"]
            },
            "taxim_o": {
                "name": "Taxim-O",
                "category": "Antibiotic",
                "uses": "Fever, ear infections, throat infections",
                "common_names": ["taxim o", "taximo", "cefixime", "zifi"]
            }
        }

    
    def _load_model(self):
        """Load trained medicine recognition model"""
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        model_path = os.path.join(base_dir, 'models', 'medicine_model_final.pth')
        labels_path = os.path.join(base_dir, 'models', 'medicine_labels.json')
        
        print(f"DEBUG: Attempting to load medicine model from: {model_path}")
        
        if not os.path.exists(model_path):
            print(f"Trained model not found at {model_path}. Using OCR-only mode.")
            print("Run train_medicine_model.py to train a model first.")
            return
        
        try:
            # Load label mapping
            if os.path.exists(labels_path):
                with open(labels_path, 'r') as f:
                    self.label_mapping = json.load(f)
            
            # Load model
            checkpoint = torch.load(model_path, map_location=self.device, weights_only=False)
            
            # Create model architecture
            num_classes = len(self.label_mapping) if self.label_mapping else checkpoint.get('num_classes', 10)
            self.model = models.resnet18(weights=None)
            num_features = self.model.fc.in_features
            
            # MATCH THE ARCHITECTURE FROM train_all.py
            self.model.fc = torch.nn.Sequential(
                torch.nn.Dropout(0.3),
                torch.nn.Linear(num_features, 256),
                torch.nn.ReLU(),
                torch.nn.Linear(256, num_classes)
            )
            
            # Load weights
            if 'model_state_dict' in checkpoint:
                self.model.load_state_dict(checkpoint['model_state_dict'])
            else:
                self.model.load_state_dict(checkpoint)
            
            self.model.to(self.device)
            self.model.eval()
            self.model_loaded = True
            
            print(f"✓ Loaded medicine classification model with {num_classes} classes")
        except Exception as e:
            print(f"Error loading model: {e}. Using OCR-only mode.")
            self.model_loaded = False
    
    def is_loaded(self) -> bool:
        """Check if model is loaded"""
        return bool(self.model_loaded) or bool(self.ocr_available)
    
    async def identify_medicine(self, image: Image.Image) -> Dict:
        """
        Identify medicine from image using both ML and OCR, then arbitrate.
        """
        try:
            medicine_name = "Unknown"
            confidence = 0.0
            method = "none"
            ocr_error = None
            
            # Phase 1: OCR Extraction & Matching (Very reliable if text is clear)
            extracted_text = ""
            ocr_match = {
                'name': 'Unknown Medicine',
                'confidence': 0.0
            }
            
            if self.ocr_available:
                extracted_text = self._extract_text(image)
                if extracted_text:
                    ocr_match = self._match_medicine(extracted_text)
            else:
                ocr_error = "Tesseract OCR not configured."

            # Phase 2: ML Prediction (Deep learning visual classification)
            ml_result = None
            if ML_AVAILABLE and self.model_loaded and self.model is not None:
                ml_result = await self._ml_predict(image)
            
            # Phase 3: Arbitration Logic
            # Rule 1: If OCR found a high-confidence match (Tier 1/2), trust it first.
            print(f"DEBUG Prediction: ML={ml_result['name'] if ml_result else 'None'}({ml_result['confidence'] if ml_result else 0:.2f}), "
                  f"OCR={ocr_match['name']}({ocr_match['confidence']:.2f})")
            
            if ocr_match.get('confidence', 0) > 0.8:
                medicine_name = ocr_match['name']
                confidence = ocr_match['confidence']
                method = "ocr"
            # Rule 2: If ML result is strong, use it (or use it to confirm OCR)
            elif ml_result and ml_result['confidence'] > 0.6:
                # If OCR had a decent match of the SAME medicine, boost confidence
                if ocr_match['name'].lower() == ml_result['name'].lower():
                    medicine_name = ml_result['name']
                    confidence = max(ml_result['confidence'], ocr_match['confidence']) + 0.1
                    confidence = min(0.99, confidence)
                    method = "ml+ocr"
                else:
                    # Otherwise prefer ML if OCR was weak
                    medicine_name = ml_result['name']
                    confidence = ml_result['confidence']
                    method = "ml"
            # Rule 3: Use whatever has higher confidence if both are weak
            elif ocr_match.get('confidence', 0) > confidence:
                medicine_name = ocr_match['name']
                confidence = ocr_match['confidence']
                method = "ocr_fallback"
            
            # Get medicine details from database
            medicine_details = self._get_medicine_details(medicine_name)
            
            # If still unknown but we have text, keep the "Unknown Medicine" name but show text
            if medicine_name == "Unknown Medicine" and not extracted_text:
                 ocr_error = self.last_ocr_error or ocr_error or "Could not find specific medicine in database."

            return {
                "medicine_name": medicine_name,
                "confidence": confidence,
                "category": medicine_details.get('category', 'Unknown'),
                "uses": medicine_details.get('uses', 'Unknown'),
                "extracted_text": extracted_text,
                "method": method,
                "error": ocr_error
            }
        
        except Exception as e:
            return {
                "medicine_name": None,
                "confidence": 0.0,
                "category": "Unknown",
                "uses": "Could not identify",
                "extracted_text": "",
                "error": str(e)
            }
    
    def _extract_text(self, image: Image.Image) -> str:
        """Extract text from medicine package using OCR with advanced preprocessing"""
        try:
            self.last_ocr_error = None
            
            # 1. Advanced Enhancement for Shiny Packaging
            import numpy as np
            import cv2
            from PIL import ImageOps
            
            # Convert to OpenCV format
            img_cv = np.array(image.convert('RGB'))
            img_cv = cv2.cvtColor(img_cv, cv2.COLOR_RGB2BGR)
            
            # Convert to grayscale
            gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
            
            # Deskew image
            def get_skew_angle(cv_img):
                # This is a simplified deskewing approach
                new_img = cv_img.copy()
                blur = cv2.GaussianBlur(new_img, (9, 9), 0)
                thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
                kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (30, 5))
                dilate = cv2.dilate(thresh, kernel, iterations=5)
                contours, _ = cv2.findContours(dilate, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
                if not contours:
                    return 0
                main_contour = max(contours, key=cv2.contourArea)
                rect = cv2.minAreaRect(main_contour)
                angle = rect[-1]
                if angle < -45:
                    angle = -(90 + angle)
                else:
                    angle = -angle
                return angle

            try:
                angle = get_skew_angle(gray)
                if abs(angle) > 1:
                    (h, w) = gray.shape[:2]
                    center = (w // 2, h // 2)
                    M = cv2.getRotationMatrix2D(center, angle, 1.0)
                    gray = cv2.warpAffine(gray, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            except Exception as e:
                print(f"Deskewing error: {e}")

            # Contrast Enhancement (CLAHE)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            gray = clahe.apply(gray)
            
            # Scale up for better OCR
            gray = cv2.resize(gray, None, fx=2.5, fy=2.5, interpolation=cv2.INTER_CUBIC)
            
            # Noise reduction
            gray = cv2.bilateralFilter(gray, 9, 75, 75)
            
            # Multi-thresholding approach
            # 1. Adaptive Gaussian Threshold
            thresh_gauss = cv2.adaptiveThreshold(
                gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                cv2.THRESH_BINARY, 11, 2
            )
            
            # 2. Otsu's threshold
            _, thresh_otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            
            # 3. Morphological operations to clean up
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
            thresh_gauss = cv2.morphologyEx(thresh_gauss, cv2.MORPH_CLOSE, kernel)
            
            # Sharpening
            sharpen_kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
            gray_sharpened = cv2.filter2D(gray, -1, sharpen_kernel)

            # Try multiple OCR configs on different thresholded images
            extracted_texts = []
            configs = [
                '--oem 3 --psm 11', # Sparse text
                '--oem 3 --psm 6',  # Single block
                '--oem 3 --psm 3',  # Auto OSD
            ]
            
            for threshold_img in [thresh_gauss, thresh_otsu, gray, gray_sharpened]:
                pil_img = Image.fromarray(threshold_img)
                for config in configs:
                    try:
                        text = pytesseract.image_to_string(pil_img, lang='eng', config=config)
                        if text.strip():
                            extracted_texts.append(text.strip())
                    except Exception as e:
                        print(f"Sub-pass OCR error: {e}")
            
            # Combine and clean all extracted text
            full_text = " ".join(extracted_texts)
            
            # Normalize common OCR errors
            full_text = full_text.replace('|', 'I').replace('0', 'O')
            
            # Clean up text
            full_text = re.sub(r'[^a-zA-Z0-9\s.,mg]', ' ', full_text)
            full_text = re.sub(r'\s+', ' ', full_text).strip()
            
            print(f"OCR extracted text (cleaned): {full_text[:200]}...")
            
            return full_text
        
        except Exception as e:
            self.last_ocr_error = str(e)
            print(f"OCR Error: {e}")
            return ""

    
    def _match_medicine(self, text: str) -> Dict:
        """Match extracted text to medicine database with improved fuzzy logic"""
        # 1. Clean and normalize the text
        text_lower = text.lower()
        # Remove common dosage patterns like 500mg, 650, 10ml etc for better brand matching
        text_clean = re.sub(r'\d+\s*(mg|g|ml|l|mcg)\b', ' ', text_lower)
        text_clean = re.sub(r'\b\d+\b', ' ', text_clean)
        text_clean = re.sub(r'\s+', ' ', text_clean).strip()
        
        words = text_clean.split()
        
        best_match = None
        best_confidence = 0.0
        
        # Helper to normalize for common typos
        def normalize_brand(s):
            return s.lower().replace('0', 'o').replace('1', 'i').replace('5', 's').replace('8', 'b').replace('-', '').replace(' ', '')

        # Tier 1: Exact / Normalized Substring Match (Strongest)
        for medicine_id, medicine_data in self.medicine_database.items():
            for brand_name in medicine_data.get('common_names', []):
                brand_norm = normalize_brand(brand_name)
                # Check if brand name is in the text (using normalized versions)
                if brand_norm in normalize_brand(text_lower):
                    # Confidence based on length and match quality
                    conf = min(0.99, 0.88 + (len(brand_name) * 0.005))
                    if conf > best_confidence:
                        best_confidence = conf
                        best_match = {
                            'name': medicine_data['name'],
                            'category': medicine_data['category'],
                            'uses': medicine_data['uses'],
                            'confidence': conf
                        }

        # Tier 2: Sequence Matcher for multi-word brands or typos
        if not best_match or best_confidence < 0.9:
            # Create sliding window candidates (1-3 words)
            candidates = words.copy()
            if len(words) > 1:
                candidates += [words[i] + " " + words[i+1] for i in range(len(words)-1)]
            if len(words) > 2:
                candidates += [words[i] + " " + words[i+1] + " " + words[i+2] for i in range(len(words)-2)]

            for medicine_id, medicine_data in self.medicine_database.items():
                for brand_name in medicine_data.get('common_names', []):
                    target = brand_name.lower()
                    
                    # Try difflib's close matches
                    matches = difflib.get_close_matches(target, candidates, n=1, cutoff=0.7)
                    if matches:
                        ratio = difflib.SequenceMatcher(None, target, matches[0]).ratio()
                        
                        # Bonus for starting with same letter or being very similar
                        if target.startswith(matches[0][0]):
                            ratio += 0.05
                            
                        conf = 0.5 + (ratio * 0.4)
                        if conf > best_confidence:
                            best_confidence = conf
                            best_match = {
                                'name': medicine_data['name'],
                                'category': medicine_data['category'],
                                'uses': medicine_data['uses'],
                                'confidence': min(0.95, conf)
                            }

        # Tier 3: Keyword heuristic (Deep search)
        if not best_match or best_confidence < 0.5:
             for medicine_id, medicine_data in self.medicine_database.items():
                brand_main = medicine_id.lower()
                # Check if any word in the text is a substantial part of the brand name
                for word in words:
                    if len(word) > 5 and word in brand_main:
                         conf = 0.45
                         if conf > best_confidence:
                            best_confidence = conf
                            best_match = {
                                'name': medicine_data['name'],
                                'category': medicine_data['category'],
                                'uses': medicine_data['uses'],
                                'confidence': conf
                            }

        return best_match or {
            'name': 'Unknown Medicine',
            'category': 'General Category',
            'uses': 'Could not identify reliably. Ensure label is upright and bright.',
            'confidence': 0.0
        }

    
    async def _ml_predict(self, image: Image.Image) -> Optional[Dict]:
        """Use trained ML model to predict medicine"""
        try:
            # Preprocess image
            transform = transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.ToTensor(),
                transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
            ])
            
            # Convert PIL to tensor
            img_tensor = transform(image).unsqueeze(0).to(self.device)
            
            # Predict
            with torch.no_grad():
                outputs = self.model(img_tensor)
                probabilities = torch.nn.functional.softmax(outputs[0], dim=0)
                confidence, predicted_idx = torch.max(probabilities, 0)
                
                confidence = confidence.item()
                predicted_idx = predicted_idx.item()
                
                # Get medicine name from label mapping
                if self.label_mapping and str(predicted_idx) in self.label_mapping:
                    medicine_name = self.label_mapping[str(predicted_idx)]
                elif predicted_idx < len(self.label_mapping):
                    medicine_name = list(self.label_mapping.values())[predicted_idx]
                else:
                    medicine_name = "Unknown"
                
                return {
                    "name": medicine_name,
                    "confidence": confidence
                }
        except Exception as e:
            print(f"ML prediction error: {e}")
            return None
    
    def _get_medicine_details(self, medicine_name: str) -> Dict:
        """Get medicine details from database"""
        medicine_lower = medicine_name.lower()
        
        # Search in database
        for med_id, med_data in self.medicine_database.items():
            if medicine_lower in med_id.lower() or any(
                medicine_lower in name.lower() for name in med_data.get('common_names', [])
            ):
                return {
                    "category": med_data.get('category', 'Unknown'),
                    "uses": med_data.get('uses', 'Unknown')
                }
        
        return {"category": "Unknown", "uses": "Unknown"}
