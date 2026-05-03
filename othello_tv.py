
import time
import sys
import os
import cv2
from watcher import OthelloWatcher, auto_detect_and_save
from detector import OthelloDetector
from navigator import OthelloNavigator

def main():
    print("=== Othello Quest TV Mode Plugin ===")
    print("Starting monitoring... Press Ctrl+C to stop.")
    
    # 嘗試用 AppleScript 自動更新視窗座標
    auto_detect_and_save()

    watcher = OthelloWatcher()
    detector = OthelloDetector()
    navigator = OthelloNavigator(watcher)
    
    consecutive_no_window = 0
    state_detected_time = 0
    COOLDOWN = 10 # Seconds to wait before detecting again after a transition
    
    try:
        while True:
            # 1. Capture screen
            img = watcher.capture_window()
            
            if img is None:
                consecutive_no_window += 1
                if consecutive_no_window % 10 == 0:
                    print("Waiting for Othello window...")
                time.sleep(2)
                continue
            
            consecutive_no_window = 0
            
            # 2. Check for end-game state
            state = detector.detect_state(img)
            
            if state and (time.time() - state_detected_time > COOLDOWN):
                print(f"!!! Match {state} detected. Transitioning to next game...")
                state_detected_time = time.time()
                
                # 3. Perform transition
                navigator.tv_mode_transition()
                
                print("Monitoring resumed.")
            
            # Wait a bit before next scan to save CPU
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\nStopping TV Mode...")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
