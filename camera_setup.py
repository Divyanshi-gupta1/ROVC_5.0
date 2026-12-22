
import cv2
import time
from picamera2 import Picamera2


class Camera:

    def __init__(self):
        self.camera = Picamera2()

    def start(self):

        config = self.camera.create_video_configuration(
            main={
                "size": (640, 480),
                "format": "BGR888"
            },
            controls={
                "FrameRate": 30
            },
            buffer_count=2
        )

        self.camera.configure(config)
        self.camera.start()

        time.sleep(2)

        print("Raspberry Pi Camera Started")

    def get_frame(self):

        frame = self.camera.capture_array()

        return frame

    def stop(self):

        self.camera.stop()
        print("Camera Stopped")
