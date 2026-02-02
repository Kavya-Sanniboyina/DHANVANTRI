# 📥 Step-by-Step Dataset Setup

Per your roadmap, we need to download the datasets from Kaggle.

## ✅ Step 1: Install Libraries
We have already installed the required libraries:
- `opencv-python`
- `kaggle`
- `torch` (PyTorch)

## 🔑 Step 2: Authenticate Kaggle
To download datasets automatically, you need a Kaggle API key.

1. **Log in to Kaggle**: Go to [kaggle.com](https://www.kaggle.com).
2. **Go to Settings**: Click your profile picture > **Settings**.
3. **Create Token**: Scroll down to the **API** section and click **"Create New Token"**.
4. **Save File**: This downloads a file named `kaggle.json`.
5. **Place File**:
   - Move this file to: `C:\Users\ramsa\.kaggle\kaggle.json`
   - *If the .kaggle folder doesn't exist, create it.*

## ⬇️ Step 3: Download Datasets
Once `kaggle.json` is in place, run the automated downloader:

```bash
cd backend/backend
python download_kaggle_data.py
```

This script will download:
1. **Skin Disease Dataset**: `shashwatwork/skin-disease-dataset` → `data/skin_images`
2. **Eye Disease Classification**: `gunavenkatdoddi/eye-diseases-classification` → `data/eye_images`
3. **Tongue Image Dataset**: `rezanurshuvro/tongue-image-dataset` → `data/tongue`
4. **Medicine Pill Image Dataset**: `vencerlanz09/medicine-pill-image-dataset` → `data/medicines`

## 📂 Step 4: Verify Structure
After downloading, your folder structure in `backend/backend/data/` will look like this:

```
data/
├── skin_images/
│   ├── Acne/
│   ├── Eczema/
│   └── ...
├── eye_images/
│   ├── Cataract/
│   └── ...
├── tongue/
│   └── ...
└── medicines/
    └── ...
```

## 🧠 Step 5: Train Models
Once the data is downloaded, train the models:

```bash
python train_all.py
```

This will create the highly accurate models you need for the app.
