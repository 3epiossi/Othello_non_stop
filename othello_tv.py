
import time
import sys
import os
import cv2
from watcher import OthelloWatcher, auto_detect_and_save
from detector import OthelloDetector
from navigator import OthelloNavigator

import argparse

def main():
    parser = argparse.ArgumentParser(description="Othello/Go Quest TV Mode Plugin")
    parser.add_argument('-g', '--game', choices=['othello', 'go'], default='othello',
                        help="Specify the game type (default: othello)")
    args = parser.parse_args()

    print(f"=== {args.game.capitalize()} Quest TV Mode Plugin ===")
    print("Starting monitoring... Press Ctrl+C to stop.")
    
    # 嘗試用 AppleScript 自動更新視窗座標
    auto_detect_and_save()

    watcher = OthelloWatcher()
    detector = OthelloDetector()
    navigator = OthelloNavigator(watcher, game_type=args.game)
    
    
    try:
        while True:
            # 1. Capture screen
            img = watcher.capture_window()
            
            
            # 2. Check for end-game state
            state = detector.detect_state(img)
            
            if state:
                print(f"!!! Match {state} detected. Transitioning to next game...")
                
                # 3. Perform transition
                
                navigator.select_app()
                navigator.exit_match()
                navigator.select_first_watch_game()

                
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
