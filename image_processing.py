import cv2

def process_image(frame):
    denoised=cv2.GaussianBlur(frame, (5,5), 0)
    gray=cv2.cvtColor(denoised, cv2.COLOR_BGR2GRAY)
    edges=cv2.Canny(gray, 50, 180)
    return gray, edges