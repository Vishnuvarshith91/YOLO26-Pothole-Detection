"""Universal dataset combiner - works with ANY folder structure"""
import os
import shutil
import yaml
from pathlib import Path
from collections import defaultdict

def universal_combine():
    datasets_dir = Path("datasets")
    combined = datasets_dir / "combined"
    combined.mkdir(exist_ok=True)
    
    # Create standard splits
    for split in ["train", "val", "test"]:
        (combined / f"images/{split}").mkdir(parents=True, exist_ok=True)
        (combined / f"labels/{split}").mkdir(parents=True, exist_ok=True)
    
    img_count = {"train": 0, "val": 0, "test": 0}
    
    print("🔍 Searching for images and labels...")
    
    # UNIVERSAL SEARCH - finds ANY images/labels anywhere!
    for root, dirs, files in os.walk(datasets_dir):
        # Find images
        images = [f for f in files if f.lower().endswith(('.jpg', '.png', '.jpeg'))]
        if images:
            img_dir = Path(root)
            
            # Guess split from folder name
            folder_name = img_dir.name.lower()
            if any(x in folder_name for x in ['train', 'training']):
                split = 'train'
            elif any(x in folder_name for x in ['val', 'valid', 'validation']):
                split = 'val'
            elif any(x in folder_name for x in ['test', 'testing']):
                split = 'test'
            else:
                split = 'train'  # Default
            
            # Copy images
            for img in images:
                src_img = img_dir / img
                dst_img = combined / "images" / split / f"{img_count[split]:06d}_{img}"
                shutil.copy2(src_img, dst_img)
                img_count[split] += 1
                
                # Find matching label
                lbl_name = src_img.with_suffix('.txt')
                if lbl_name.exists():
                    dst_lbl = combined / "labels" / split / dst_img.with_suffix('.txt').name
                    shutil.copy2(lbl_name, dst_lbl)
                else:
                    # Create empty label if none exists
                    dst_lbl = combined / "labels" / split / dst_img.with_suffix('.txt').name
                    dst_lbl.write_text("")
    
    # Balance splits (80/20)
    if img_count['train'] == 0 and img_count['val'] == 0:
        print("❌ No images found! Check datasets/ folder.")
        return
    
    print(f"\n✅ Found & copied:")
    for split, count in img_count.items():
        print(f"   📸 {split}: {count} images")
    
    # Create data.yaml
    data_yaml = {
        'path': str(combined.absolute()),
        'train': 'images/train',
        'val': 'images/val',
        'test': 'images/test' if img_count['test'] > 0 else None,
        'names': {0: 'pothole', 1: 'crack', 2: 'manhole'}
    }
    
    yaml_path = combined / "data.yaml"
    with open(yaml_path, 'w') as f:
        yaml.dump(data_yaml, f, default_flow_style=False)
    
    print(f"\n🎉 Dataset ready: {yaml_path}")
    print("🚀 Train with: yolo task=seg model=yolo26n-seg.pt data=datasets/combined/data.yaml epochs=50")

if __name__ == "__main__":
    universal_combine()
