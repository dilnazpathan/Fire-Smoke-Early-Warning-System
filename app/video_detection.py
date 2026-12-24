from ultralytics import YOLO
from alert_system import generate_alert

model = YOLO("models/best.pt")

results = model.predict(
    source="videos/sample_test.mp4",
    conf=0.25,
    save=True,
    stream=True,
    project="results",
    name="alert_detection"
)

for result in results:
    detections = []

    for box in result.boxes:
        class_id = int(box.cls[0])
        detections.append(model.names[class_id])

    print(generate_alert(detections))

print("Alert detection completed!")