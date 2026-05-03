
import os
import subprocess
import numpy as np
import cv2
from mss import MSS

class OthelloWatcher:
    def __init__(self, app_name="Runner"):
        self.app_name = app_name
        self.window_bounds = self._load_bounds()

    def _load_bounds(self):
        """Load window bounds from config file as a fallback."""
        config_path = "window_config.txt"
        if os.path.exists(config_path):
            try:
                with open(config_path) as f:
                    parts = [int(x.strip()) for x in f.read().split(',')]
                bounds = {"left": parts[0], "top": parts[1], "width": parts[2], "height": parts[3]}
                print(f"已從 window_config.txt 載入初始視窗設定: {bounds}")
                return bounds
            except Exception as e:
                print(f"讀取 window_config.txt 失敗: {e}")
        return None

    def get_window_bounds(self):
        """Dynamically fetch window bounds via AppleScript to handle window movement."""
        script = f'''
        tell application "System Events"
            if exists process "{self.app_name}" then
                tell process "{self.app_name}"
                    set win to window 1
                    set {{x, y}} to position of win
                    set {{w, h}} to size of win
                    return {{x, y, w, h}}
                end tell
            else
                return "Not Running"
            end if
        end tell
        '''
        try:
            result = subprocess.check_output(['osascript', '-e', script]).decode('utf-8').strip()
            if result != "Not Running":
                parts = [int(float(p.strip())) for p in result.split(',')]
                # Update cached bounds dynamically!
                self.window_bounds = {
                    "left": parts[0],
                    "top": parts[1],
                    "width": parts[2],
                    "height": parts[3]
                }
                return self.window_bounds
        except Exception:
            # If user moves window while a popup blocks permissions, etc.
            pass 
            
        # Fallback to whatever bounds we had last known
        return self.window_bounds

    def capture_window(self):
        # ALWAYS fetch latest bounds before capturing to handle window movement!
        bounds = self.get_window_bounds()
        
        with MSS() as sct:
            if bounds:
                monitor = bounds
            else:
                monitor = sct.monitors[1]  # Full primary screen as last resort

            screenshot = sct.grab(monitor)
            img = np.array(screenshot)[:, :, :3]  # BGRA -> BGR
            return img


def auto_detect_and_save():
    """
    Try to detect the Othello window via AppleScript and save to window_config.txt.
    """
    script = '''
    tell application "System Events"
        tell process "Runner"
            set win to window 1
            set {x, y} to position of win
            set {w, h} to size of win
            return {x, y, w, h}
        end tell
    end tell
    '''
    try:
        result = subprocess.check_output(['osascript', '-e', script]).decode('utf-8').strip()
        parts = [int(float(p.strip())) for p in result.split(',')]
        x, y, w, h = parts[0], parts[1], parts[2], parts[3]
        with open("window_config.txt", "w") as f:
            f.write(f"{x},{y},{w},{h}")
        print(f"自動偵測成功！視窗座標已存到 window_config.txt: left={x}, top={y}, width={w}, height={h}")
        return True
    except Exception as e:
        print(f"自動偵測失敗 (權限不足或未開啟遊戲?): {e}")
        return False

if __name__ == "__main__":
    import sys
    os.makedirs("image", exist_ok=True)
    
    auto_detect_and_save()
    
    watcher = OthelloWatcher()
    bounds = watcher.get_window_bounds()
    if bounds:
        print(f"Current dynamic window bounds: {bounds}")
    img = watcher.capture_window()
    if img is not None:
        cv2.imwrite("image/watcher_test.png", img)
        print(f"截圖成功，尺寸: {img.shape} -> image/watcher_test.png")
    else:
        print("截圖失敗。")
