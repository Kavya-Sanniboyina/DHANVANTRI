"""
Kaggle Dataset Downloader
Follows the requested roadmap to download medical datasets.

Pre-requisites:
1. You must have a Kaggle account.
2. You must have an API key (kaggle.json).
   - Go to Kaggle > Account > Create New API Token.
   - Place 'kaggle.json' in C:/Users/ramsa/.kaggle/ or current directory.
"""

import os
import shutil
import subprocess
from pathlib import Path

# Define target structure (mapped to our project's data directory)
BASE_DIR = Path(__file__).parent / 'data'
DATASETS = {
    "skin": "shashwatwork/skin-disease-dataset",  # Matches "Skin Disease Dataset"
    "eye": "gunavenkatdoddi/eye-diseases-classification", # Matches "Eye Disease Dataset"
    "tongue": "rezanurshuvro/tongue-image-dataset", # Matches "Tongue Image Dataset" (Approx)
    "medicines": "vencerlanz09/medicine-pill-image-dataset" # Matches "Medicine Pill Image Dataset"
}

def check_kaggle_auth():
    """Check if Kaggle API is reachable"""
    print("🔍 Checking Kaggle authentication...")
    try:
        subprocess.run(["kaggle", "datasets", "list"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print("✅ Kaggle API is ready.")
        return True
    except subprocess.CalledProcessError:
        print("❌ Kaggle API not authenticated.")
        print("   Please place 'kaggle.json' in C:\\Users\\ramsa\\.kaggle\\")
        print("   Or run: set KAGGLE_USERNAME=... & set KAGGLE_KEY=...")
        return False
    except FileNotFoundError:
        print("❌ 'kaggle' command not found. Installing...")
        os.system("pip install kaggle")
        return False

def download_and_organize():
    if not check_kaggle_auth():
        return

    print("\n🚀 Starting Dataset Download (Step 2 of Roadmap)...")
    
    BASE_DIR.mkdir(exist_ok=True)

    for category, dataset_slug in DATASETS.items():
        print(f"\n📥 Downloading {category.upper()} dataset: {dataset_slug}...")
        
        target_dir = BASE_DIR / (category + "_images") if category != "medicines" and category != "tongue" else BASE_DIR / category
        if category == "tongue": target_dir = BASE_DIR / "tongue"
        
        target_dir.mkdir(exist_ok=True)
        
        # Download
        cmd = f"kaggle datasets download -d {dataset_slug} --unzip -p \"{target_dir}\""
        result = os.system(cmd)
        
        if result == 0:
            print(f"✅ Successfully downloaded {category}.")
            # reorganization might be needed depending on dataset structure
            # e.g. if it unzips into a subfolder
        else:
            print(f"⚠️ Failed to download {category}. You may need to accept rules on Kaggle website first.")
            print(f"   Please visit: https://www.kaggle.com/datasets/{dataset_slug}")

    print("\n✅ Download process finished.")
    print(f"📂 Data is located at: {BASE_DIR}")

if __name__ == "__main__":
    download_and_organize()
