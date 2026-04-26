"""Train YOLO26 model on combined pothole datasets"""
from ultralytics import YOLO
import yaml
from pathlib import Path
import torch


def train_yolo26(data_yaml: str, config_path: str = "config/config.yaml"):
    """
    Train YOLO26 segmentation model
    
    Args:
        data_yaml: Path to dataset configuration file
        config_path: Path to app configuration file
    """
    # Load configuration
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    
    training_config = config['training']
    
    print("🚀 Starting YOLO26 Training...")
    print(f"📊 Dataset: {data_yaml}")
    print(f"🎯 Epochs: {training_config['epochs']}")
    print(f"📦 Batch Size: {training_config['batch_size']}")
    print(f"🖼️  Image Size: {training_config['imgsz']}")
    
    # Check for GPU
    device = 'cuda:0' if torch.cuda.is_available() else 'cpu'
    print(f"💻 Device: {device}")
    
    # Initialize model
    model = YOLO('yolo26n-seg.pt')  # Start with pretrained YOLO26 segmentation
    
    # Train model
    results = model.train(
        data=data_yaml,
        epochs=training_config['epochs'],
        batch=training_config['batch_size'],
        imgsz=training_config['imgsz'],
        patience=training_config['patience'],
        optimizer=training_config['optimizer'],
        lr0=training_config['lr0'],
        device=device,
        project='runs/train',
        name='yolo26_pothole',
        exist_ok=True,
        pretrained=True,
        augment=training_config['augment'],
        verbose=True,
        plots=True
    )
    
    # Save best model
    best_model_path = Path("runs/train/yolo26_pothole/weights/best.pt")
    output_path = Path("models/best_yolo26.pt")
    output_path.parent.mkdir(exist_ok=True)
    
    if best_model_path.exists():
        import shutil
        shutil.copy(best_model_path, output_path)
        print(f"\n✅ Training completed!")
        print(f"📦 Best model saved to: {output_path}")
        print(f"📊 mAP: {results.results_dict.get('metrics/mAP50-95(B)', 'N/A')}")
    else:
        print("❌ Training failed - best model not found!")
    
    return results


if __name__ == "__main__":
    # Download datasets first
    from download_datasets import download_datasets, prepare_combined_dataset
    
    print("Step 1: Downloading datasets...")
    if download_datasets():
        print("\nStep 2: Preparing combined dataset...")
        data_yaml = prepare_combined_dataset()
        
        print("\nStep 3: Training YOLO26 model...")
        train_yolo26(str(data_yaml))
    else:
        print("❌ Failed to download datasets. Please setup Kaggle API first.")
