from ultralytics import YOLO
model =YOLO("yolo26n.pt")

def detect_object(frame):
    results=model.predict(frame, imgsz=320, conf=0.40, verbose=False, device="cpu")
    output=results[0].plot()
    return output
