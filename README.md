# Gesture Mouse V0
Free webcam-based prototype for Windows, using Python 3.11 (64-bit recommended). No glove or external hardware required. Dependencies are pinned to a legacy MediaPipe release supporting the Solutions Hands API.

## Setup (PowerShell, inside extracted folder)
```
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe main.py --preview
```
Press M in the camera window to activate recognition. Preview never sends mouse actions. Press Q to quit. For real control run `.\.venv\Scripts\python.exe main.py` and press M. Keep the camera window accessible; M/Q require its focus. Ctrl+C in the terminal also exits. PyAutoGUI corner failsafe remains enabled during operation: move the physical mouse to a screen corner to abort. Test on a blank desktop or disposable document first.

## Gestures
- Index finger extended, other fingers curled: move.
- Thumb + index pinch: hold left button; release to click or drag.
- Thumb + middle pinch: right click once per gesture.
- Index + middle extended and separated, ring and pinky curled: move hand vertically to scroll.
- Index + middle extended and touching, ring and pinky curled: swipe left/right for previous/next tab (Ctrl+Shift+Tab / Ctrl+Tab); swipe up/down for Alt+Tab / Alt+Shift+Tab window switching. Release the pose between swipes. Shortcuts act on the foreground application; focus your browser first for tab switching. Preview displays the last recognized direction without sending shortcuts. Windows window switching follows OS ordering, not a fixed spatial order.
- Relax hand or remove from camera: idle, release held button.

Use good lighting, one hand, palm facing camera. Tracking maps the central 70% of camera coordinates to the primary screen. Thresholds in gestures.py are initial heuristics, not calibrated for your hand. Camera failure: try `main.py --camera 1`. If Python 3.11 is missing, install it from python.org. No PowerShell activation is required. No images are saved or uploaded by this program.

## Validation
Preview each gesture, then test cursor movement, click, drag, right click, scroll, pause and tracking loss. Five pure Python unit tests cover basic classification and coordinate bounds. Webcam, dependency installation and OS mouse behavior require local verification. V0 is not a wireless glove and does not provide true 3D tracking or multitouch.
