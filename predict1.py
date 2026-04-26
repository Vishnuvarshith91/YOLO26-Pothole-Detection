from ultralytics import YOLO

model = YOLO("models/Best_Yolo26.pt")

results = model.predict(
    source="potholes9.png",
    save=True,
    project="outputs",
    name="test"
)