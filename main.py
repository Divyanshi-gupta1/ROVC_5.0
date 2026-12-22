import cv2

from camera_setup import Camera
from qr_code_detection import QRScanner
from object_detection import detect_object
from image_processing import process_image

camera=Camera()
qr=QRScanner()

try:
    camera.start()
    while True:
        frame=camera.get_frame()
        if frame is None:
            continue
        
        # Image processing
        gray, edges = process_image(frame)
        #QR detection
        frame=qr.scan(frame)
        #Object detection
        frame=detect_object(frame)

        cv2.imshow("ROV Camera", frame)
        cv2.imshow("Grayscale", gray)
        cv2.imshow("Edge Detection", edges)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    camera.stop()
    cv2.destroyAllWindows()
    