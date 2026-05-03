# Othello Quest TV Mode Plugin (macOS)

這是一個專為 macOS 上的 **Othello Quest (黑白棋冒險)** 遊戲開發的自動化外掛。它模仿了 Lichess 的 TV 模式，能夠在目前觀戰的對局結束後，自動返回列表並跳轉至下一場熱門對局，實現無間斷的自動觀戰體驗。

## 🌟 核心特色

* **自動化流程**：偵測到對局結束（勝負、平手、超時或投降）時，自動執行「退出 -> 返回列表 -> 進入下一局」。
* **動態視窗追蹤**：採用即時座標抓取技術，即使在程式執行過程中移動 Othello 視窗，點擊與截圖依然能精準跟隨。
* **強韌的文字辨識 (OCR)**：使用 Google Tesseract OCR 引擎辨識結算畫面，不受玩家 ID 或介面微調影響。
* **高效能截圖**：利用 `mss` 庫進行原生級截圖，支援 Retina 高解析度螢幕。

## 📋 系統需求

* **作業系統**：macOS
* **必備軟體**：
  * [Othello Quest]
  * Python 3.x
  * Tesseract OCR (`brew install tesseract`)

## ⚙️ 安裝步驟

1. **安裝 Python 依賴套件**：

   ```bash
   pip3 install pyautogui opencv-python mss numpy pytesseract
   ```

2. **確認 Tesseract 路徑**：
   確保你的系統路徑中可以找到 `tesseract`（通常安裝在 `/opt/homebrew/bin/tesseract`）。

## 🚀 使用方法

1. **開啟 Othello Quest**。
2. **進入任意一場比賽開始觀戰**。
3. **執行主程式**：

   ```bash
   python3 othello_tv.py
   ```

4. **授權權限**（僅限第一次執行）：
   * **輔助使用 (Accessibility)**：允許程式模擬滑鼠點擊與獲取視窗座標。
   * **螢幕錄製 (Screen Recording)**：允許程式讀取遊戲畫面以辨識狀態。

## 📂 檔案結構

* `othello_tv.py`：主程式進入點，負責監控循環與邏輯調度。
* `watcher.py`：負責視窗動態定位與畫面擷取。
* `detector.py`：利用 OCR 偵測對局是否結束。
* `navigator.py`：負責精準模擬點擊行為。
* `window_config.txt`：儲存最後一次成功定位的視窗座標。
* `assets/`：存放開發參考用的原始影像素材。

## ⚠️ 注意事項

* 請勿在程式執行自動換局動作時手動操作滑鼠，以免干擾座標定位。
* 建議將 Othello 視窗保持在適當大小，過小的視窗可能會降低 OCR 辨識率。
