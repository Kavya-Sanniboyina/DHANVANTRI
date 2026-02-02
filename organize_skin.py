import os
import shutil
from pathlib import Path

def move_skin_images():
    source_base = Path(r"c:\Users\ramsa\healthcare-qisfest\archive (1)\SkinDisease\SkinDisease")
    target_base = Path(r"c:\Users\ramsa\healthcare-qisfest\backend\backend\data\skin_images")
    
    target_base.mkdir(parents=True, exist_ok=True)
    
    print(f"📂 Processing Skin Dataset from {source_base}...")
    
    # Check both train and test folders
    for split in ['train', 'test']:
        split_path = source_base / split
        if not split_path.exists():
            continue
            
        print(f"Processing {split} split...")
        
        # Iterate over classes
        for class_dir in split_path.iterdir():
            if class_dir.is_dir():
                class_name = class_dir.name
                # Sanitize name if needed (optional)
                target_class_dir = target_base / class_name
                target_class_dir.mkdir(exist_ok=True)
                
                # Move images
                count = 0
                for img in class_dir.glob("*"):
                    if img.is_file():
                        # Handle duplicate names by renaming
                        target_file = target_class_dir / img.name
                        if target_file.exists():
                            target_file = target_class_dir / f"{split}_{img.name}"
                        
                        try:
                            shutil.copy2(img, target_file)
                            count += 1
                        except Exception as e:
                            print(f"Error copying {img}: {e}")
                            
                print(f"   Moved {count} images for {class_name}")

if __name__ == "__main__":
    move_skin_images()
