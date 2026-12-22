import cv2

from camera_setup import Camera
from qr_code_detection import QRScanner

camera=Camera()
qr=QRScanner()

try:
    camera.start()
    while True:
        frame=camera.get_frame()
        if frame is None:
            continue
        frame=qr.scan(frame)
        cv2.imshow("ROV Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    camera.stop()
    cv2.destroyAllWindows()
    