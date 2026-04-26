import os
from pathlib import Path
from ultralytics import YOLO

def evaluate():
    print("🚀 Starting Model Evaluation on Multiple Datasets...")
    
    # Load the trained model
    model_path = "models/Best_Yolo26.pt"
    try:
        model = YOLO(model_path)
        print(f"✅ Loaded model from {model_path}")
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        print("Falling back to pretrained model yolo26n-seg.pt")
        model = YOLO("yolo26n-seg.pt")

    # Find all data.yaml files in datasets directory
    datasets_dir = Path("datasets")
    yaml_files = list(datasets_dir.glob("*/data.yaml"))

    if not yaml_files:
        print("❌ No data.yaml files found in datasets subdirectories!")
        return

    print(f"\n🔍 Found {len(yaml_files)} dataset(s) to evaluate.")

    for data_yaml in yaml_files:
        dataset_name = data_yaml.parent.name
        print("\n" + "="*60)
        print(f"📊 Running validation on dataset: {dataset_name}")
        print("="*60)
        
        try:
            metrics = model.val(
                data=str(data_yaml),
                split="val", # Specify validation split
                device="cpu", # Change to 'cuda:0' if you have a GPU
                verbose=True
            )

            print(f"\n📈 Results for {dataset_name}:")
            print("-" * 50)
            print(f"mAP50-95 (Box): {metrics.box.map:.4f}")
            print(f"mAP50 (Box): {metrics.box.map50:.4f}")
            print(f"mAP75 (Box): {metrics.box.map75:.4f}")
            
            # If the model supports segmentation, print mask metrics too
            if hasattr(metrics, 'seg') and metrics.seg is not None:
                print("-" * 50)
                print(f"mAP50-95 (Mask): {metrics.seg.map:.4f}")
                print(f"mAP50 (Mask): {metrics.seg.map50:.4f}")
                print(f"mAP75 (Mask): {metrics.seg.map75:.4f}")
                
            print(f"Results saved to: {metrics.save_dir}")
            
        except Exception as e:
            print(f"❌ Error evaluating dataset {dataset_name}: {e}")

    print("\n✅ All evaluations completed!")

if __name__ == "__main__":
    evaluate()
