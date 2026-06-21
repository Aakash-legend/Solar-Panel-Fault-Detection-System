from ultralytics import YOLO

model = YOLO("runs/detect/train/weights/best.pt")

results = model.predict(
    source="sample.jpg",
    save=True,
    conf=0.25
)

for r in results:
    for box in r.boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])

        print("Class:", model.names[cls])
        print("Confidence:", conf)