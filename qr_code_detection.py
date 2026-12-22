import cv2

class QRScanner:
    def __init__(self):
        self.detector=cv2.QRCodeDetector()
        self.detected_codes=set()
        
    def scan(self, frame):
        data, points, _ = self.detector.detectAndDecode(frame)
        
        if points is not None:
            points=points[0].astype(int)
            
            #Draw green boundary around QR code
            for i in range(4):
                pt1=tuple(points[i])
                pt2=tuple(points[(i+1)%4])
                cv2.line(frame, pt1, pt2, (0,255,0), 3)
            
            #Print decoded QR content   
            if data:
                if data not in self.detected_codes:
                    print("QR Code Detected Text:- ", data)
                    self.detected_codes.add(data)
                    
                cv2.putText(frame, data[:40], tuple(points[0]), cv2.FONT_HERSHEY_SIMPLEX, 
                            0.6, (0,255,0),2)
        return frame
                