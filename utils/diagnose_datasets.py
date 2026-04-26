"""Diagnose dataset folder structure"""
import os
from pathlib import Path

def diagnose():
    print("🔍 Scanning datasets/ folder...")
    datasets_dir = Path("datasets")
    
    if not datasets_dir.exists():
        print("❌ datasets/ folder not found!")
        return
    
    print(f"\n📁 Found {len(list(datasets_dir.iterdir()))} items in datasets/")
    
    for item in datasets_dir.iterdir():
        print(f"\n📂 {item.name} ({'DIR' if item.is_dir() else 'FILE'})")
        
        if item.is_dir():
            # Look for images/labels
            for root, dirs, files in os.walk(item):
                if 'image' in root.lower() or 'img' in root.lower():
                    print(f"  📸 Images found: {len([f for f in files if f.lower().endswith(('.jpg','.png'))])}")
                if 'label' in root.lower():
                    print(f"  📝 Labels found: {len([f for f in files if f.endswith('.txt')])}")
    
    # Show exact structure
    print("\n📋 FULL TREE:")
    for root, dirs, files in os.walk(datasets_dir):
        level = root.replace(str(datasets_dir), '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 2 * (level + 1)
        for file in files[:5]:  # First 5 files
            print(f"{subindent}{file}")

if __name__ == "__main__":
    diagnose()
