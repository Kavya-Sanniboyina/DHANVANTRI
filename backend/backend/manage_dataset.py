"""
Dataset Manager & Trainer
Helps organize disease data and run training.
"""

import os
import shutil
from pathlib import Path
import sys

# Define base paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / 'data'
MODELS_DIR = BASE_DIR / 'models'

CATEGORIES = {
    'skin': DATA_DIR / 'skin_images',
    'eye': DATA_DIR / 'eye_images',
    'nail': DATA_DIR / 'nail_images',
    'tongue': DATA_DIR / 'tongue',  # Note: logic handles 'tounge' typo in main script
    'medicines': DATA_DIR / 'medicines'
}

def scan_dataset():
    """Scan and report current dataset status"""
    print(f"\n{'='*20} Dataset Status {'='*20}")
    
    total_images = 0
    
    for category, path in CATEGORIES.items():
        if not path.exists():
            print(f"❌ {category.title()}: Directory not found at {path}")
            continue
            
        # Get diseases (subfolders)
        diseases = [d for d in path.iterdir() if d.is_dir()]
        print(f"\n📂 {category.title()} ({len(diseases)} conditions defined):")
        
        if not diseases:
            print("   (No disease folders found. Create folders like 'Acne', 'Rash' inside here)")
        
        for disease in diseases:
            # Count images
            images = list(disease.glob('*.jpg')) + list(disease.glob('*.png')) + list(disease.glob('*.jpeg'))
            count = len(images)
            total_images += count
            status = "✅" if count > 5 else "⚠️"
            print(f"   - {disease.name}: {count} images {status}")
            
    print(f"\nTotal Images in System: {total_images}")
    print("=" * 60)

def create_structure():
    """Create missing directory structure"""
    print("\n🛠️  Creating data structure...")
    for category, path in CATEGORIES.items():
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            print(f"   Created {path}")
            
    # Create some example disease folders if empty
    examples = {
        'skin': ['Acne', 'Eczema', 'Melanoma', 'Psoriasis'],
        'eye': ['Conjunctivitis', 'Cataract', 'Uveitis'],
        'nail': ['Fungus', 'Melanonychia'],
        'tongue': ['Healthy', 'Coated']
    }
    
    for cat, diseases in examples.items():
        path = CATEGORIES[cat]
        for disease in diseases:
            d_path = path / disease
            if not d_path.exists():
                d_path.mkdir(exist_ok=True)
                # Create a dummy text file so git keeps the folder or user sees it
                (d_path / '.keep').touch()
    
    print("✅ Structure created. You can now drop images into these folders.")

def run_training():
    """Run the training script"""
    print("\n🚀 Starting Training Process...")
    print("This will take some time depending on the number of images.")
    
    try:
        # Import the training function directly if possible, or run as subprocess
        # Running as subprocess is safer to avoid context pollution
        import subprocess
        process = subprocess.Popen(
            [sys.executable, 'train_all.py'],
            cwd=BASE_DIR,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        print("Training started... (streaming output)")
        
        # Stream output
        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                print(output.strip())
        
        if process.returncode == 0:
            print("\n✅ Training Complete! Models saved to 'models/' directory.")
        else:
            print("\n❌ Training Failed. Check error logs.")
            print(process.stderr.read())
            
    except Exception as e:
        print(f"Error running training: {e}")

def main():
    while True:
        print("\n🏥 Dhanvantari Training Center")
        print("1. Scan Dataset Status")
        print("2. Create/Repair Folder Structure")
        print("3. Train Models")
        print("4. Exit")
        
        choice = input("\nSelect an option (1-4): ")
        
        if choice == '1':
            scan_dataset()
        elif choice == '2':
            create_structure()
        elif choice == '3':
            run_training()
        elif choice == '4':
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    # Check if arguments provided for automation
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--train', action='store_true', help='Run training immediately')
    parser.add_argument('--scan', action='store_true', help='Scan dataset immediately')
    args = parser.parse_args()
    
    if args.train:
        run_training()
    elif args.scan:
        scan_dataset()
    else:
        main()
