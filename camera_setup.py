import cv2

class Camera:
    def __init__(self, camera_id=0):
        self.camera_id=camera_id
        self.cap=None
        
    def start(self):
        self.cap=cv2.VideoCapture(self.camera_id)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        if not self.cap.isOpened():
            raise RuntimeError("Camera not found")
        
    def get_frame(self):
        ret, frame=self.cap.read()
        if not ret:
            return None
        
        return frame
    
    def stop(self):
        if self.cap is not None:
            self.cap.release()
            