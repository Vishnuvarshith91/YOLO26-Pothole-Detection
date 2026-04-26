# micro_train.py - 30 Second Pothole Tune
from ultralytics import YOLO

model = YOLO('yolo26n.pt')  # Fast detection model

results = model.train(
    data='datasets/combined/data.yaml',
    epochs=1,
    imgsz=320,
    batch=4,
    save=True,
    project='models',
    name='micro_pothole'
)

print('✅ MICRO-TRAINING COMPLETE!')
