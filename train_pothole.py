# train_pothole.py - Production Training Script
from ultralytics import YOLO
import torch

print("🚀 Starting YOLO26 Pothole Training...")
print(f"GPU Available: {torch.cuda.is_available()}")

model = YOLO('yolo26n-seg.pt')  # Pretrained segmentation

results = model.train(
    data='datasets/combined/data.yaml',
    epochs=50,           # Full training
    imgsz=640,
    batch=16,            # Adjust if GPU memory error
    patience=15,
    optimizer='auto',
    lr0=0.01,
    save=True,
    project='models',
    name='pothole_production',
    plots=True,
    verbose=True
)
print("\n🎉 TRAINING COMPLETE!")
print(f"mAP50: {results.results_dict['metrics/mAP50(B)']:.3f}")
print(f"mAP50-95: {results.results_dict['metrics/mAP50-95(B)']:.3f}")
print("\n✅ Best model saved: models/pothole_production/weights/best.pt")
