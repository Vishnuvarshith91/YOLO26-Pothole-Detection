"""Auto-split train into 80/20 train/val"""
import shutil
import random
from pathlib import Path

def split_train_val():
    train_imgs = list(Path("datasets/combined/images/train").glob("*.jpg"))
    random.shuffle(train_imgs)
    
    split_idx = int(0.8 * len(train_imgs))  # 80/20 split
    
    # Move 20% to val
    val_imgs = train_imgs[split_idx:]
    for img in val_imgs:
        # Move image
        shutil.move(img, Path("datasets/combined/images/val") / img.name)
        # Move label
        lbl = Path("datasets/combined/labels/train") / img.with_suffix(".txt").name
        if lbl.exists():
            shutil.move(lbl, Path("datasets/combined/labels/val") / lbl.name)
    
    print(f"✅ Split complete!")
    print(f"📸 Train: {split_idx} images")
    print(f"📸 Val: {len(val_imgs)} images")

if __name__ == "__main__":
    split_train_val()
