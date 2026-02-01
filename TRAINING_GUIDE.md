# 🏥 Medical AI Training Guide

This guide explains how to **collect data**, **train your own models**, and **get accurate Ayurvedic predictions** with Dhanvantari AI.

---

## 🚀 Quick Start (Simulation)

To prove the system works, I have enabled a **Synthetic Data Mode**.
1. **Generated Dummy Data**: Created placeholder images for Skin, Eye, Tongue, and Nail conditions.
2. **Trained Models**: Ran the training script on this data.
3. **Ready to Predict**: The system now uses these trained models!

---

## 📂 Step 1: Collect & Organize Data

To make the AI accurate for **real world usage**, you need real images.

### 1. Structure
Go to `backend/backend/data/` and you will see folders:

```
data/
├── skin_images/       <-- Put skin disease folders here
│   ├── Acne/
│   ├── Eczema/
│   └── Psoriasis/
├── eye_images/
│   ├── Conjunctivitis/
│   └── Cataract/
├── tongue/
│   ├── Healthy/
│   └── Coated/
└── nail_images/
    ├── Fungus/
    └── Healthy/
```

### 2. How to Add Data
1. **Create a folder** for the disease (e.g., `data/skin_images/Rosacea`).
2. **Drop images** (JPG/PNG) into that folder.
   - *Tip: You need at least 10-20 images per disease for decent results.*
   - *Tip: Images should be clear and well-lit.*

---

## 🧠 Step 2: Train the Models

Once you have added your data (or to retrain on the synthetic data):

1. Open a terminal in `backend/backend`:
   ```bash
   cd backend/backend
   ```

2. Run the **Dataset Manager**:
   ```bash
   python manage_dataset.py
   ```

3. Select **Option 3: Train Models**.
   - The system will scan all folders.
   - It will train deep learning models (ResNet18) for each category.
   - Models are saved to `backend/backend/models/`.

---

## 🔍 Step 3: Predictive Analysis

1. **Restart the Backend** (to load new models):
   ```bash
   python main.py
   ```

2. **Go to Visual Diagnosis** in the app.
3. **Upload an Image**.
   - The system will use your *newly trained models* to predict the disease.
   - It will then look up **Ayurvedic Remedies** for that specific prediction.

---

## 🌿 Step 4: Ayurvedic Suggestions

The system maps the predicted disease text (e.g., "Acne") to the database in `services/ayurvedic_remedies.py`.

- If you add a **new disease** (e.g., "Rosacea"):
  - The AI will predict "Rosacea" correctly.
  - To get remedies, you may need to add "Rosacea" to `services/ayurvedic_remedies.py`.
  - *Fallback: If not found, it gives general skin care advice.*

---

## 🛠️ Utilities

- **`manage_dataset.py`**: Main tool to scan data and run training.
- **`generate_dummy_data.py`**: Creates synthetic testing data if you don't have real images yet.
- **`train_all.py`**: The core training logic (PyTorch).

---

### 💡 Pro Tip
For best accuracy, collect **diverse** images (different skin tones, lighting conditions, angles). 
Start with 2-3 common diseases per category to test.
