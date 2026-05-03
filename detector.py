
import cv2
import numpy as np
import pytesseract

class OthelloDetector:
    def __init__(self, assets_dir="assets"):
        # We are moving from template matching to OCR for more robust detection
        pass

    def detect_state(self, screen_img):
        """
        Detect if the end-game dialog is present using OCR.
        """
        if screen_img is None:
            return None

        # To speed up OCR and reduce false positives, we crop the central area
        # where the popup appears. The popup is roughly the middle 60% of the screen.
        h, w = screen_img.shape[:2]
        center_crop = screen_img[int(h*0.3):int(h*0.8), int(w*0.2):int(w*0.8)]
        
        # Convert to grayscale for better OCR
        gray = cv2.cvtColor(center_crop, cv2.COLOR_BGR2GRAY)
        
        # Optionally threshold the image to make text pop out
        # _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
        
        # Run OCR
        text = pytesseract.image_to_string(gray).lower()
        
        # Check for keywords that appear on the end-game popup
        keywords = ["wins", "review", "share", "play now"]
        
        for kw in keywords:
            if kw in text:
                print(f"Detected end-game state via keyword: '{kw}'")
                return "end_game"

        return None

if __name__ == "__main__":
    detector = OthelloDetector()
    print("OthelloDetector initialized with OCR mode.")
