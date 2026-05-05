
import pyautogui
import time

class OthelloNavigator:
    def __init__(self, watcher, game_type='othello'):
        self.watcher = watcher
        self.game_type = game_type
        pyautogui.PAUSE = 0.5 # Add a small pause between actions

    def _click_relative(self, rel_x, rel_y):
        bounds = self.watcher.get_window_bounds()
        if not bounds:
            print("Window not found, cannot click.")
            return False
        
        abs_x = bounds["left"] + (bounds["width"] * rel_x)
        abs_y = bounds["top"] + (bounds["height"] * rel_y)
        
        print(f"Clicking at ({abs_x}, {abs_y}) - Relative ({rel_x}, {rel_y})")
        pyautogui.click(abs_x, abs_y)
        return True

    def select_app(self):
        print("select othello quest...")
        self._click_relative(0.05, 0.5)

    def exit_match(self):
        print("Exiting match...")
        # Back arrow (←) at approx x=22, y=70 in a 623x863 window
        # Relative: (22/623, 70/863) ≈ (0.035, 0.081)
        self._click_relative(0.035, 0.081)
        # self._click_relative(0.035, 0.081)
        time.sleep(0.8) # Wait for animation

    def select_first_watch_game(self):
        print(f"Selecting first game in {self.game_type} quest list...")
        # First entry 'Watch' button is on the right side
        if self.game_type == 'go':
            # Approx x=90%, y=23.5% (shifted down due to 9x9/13x13 tabs)
            self._click_relative(0.90, 0.235)
        else:
            # Approx x=90%, y=19%
            self._click_relative(0.90, 0.19)

    def tv_mode_transition(self):
        """Execute the full transition sequence."""
        self.exit_match()
        # The back button directly takes us to the watch list, so just click the first game.
        self.select_first_watch_game()
        print("TV Mode transition complete.")

if __name__ == "__main__":
    from watcher import OthelloWatcher
    watcher = OthelloWatcher()
    nav = OthelloNavigator(watcher)
    print("Navigator initialized. Coordinates may need adjustment.")
