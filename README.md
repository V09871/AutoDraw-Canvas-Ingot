# Auto-Draw Bot

A Python automation script that reads a local image file, converts it into a 1-bit black-and-white matrix, and automatically paints it onto any digital canvas by controlling system mouse actions.

## Features

* **Image-to-Vector Mapping:** Converts any image (`.png`, `.jpg`) into an optimized 1-bit grid.
* **Fail-Safe Mechanism:** Instant emergency abort by jerking the mouse cursor to the top-left corner of the screen.
* **Universal Canvas Support:** Works with MS Paint, browser games (e.g., Skribbl.io), or any desktop drawing software.
* **Zero-Duration Dragging:** Speeds up execution using minimal mouse delays.

## Prerequisites

Before running the script, ensure you have Python 3.x installed along with the required libraries:

```bash
pip install pyautogui pillow
```

## Setup & Configuration

1. Place an image named `logo.png` in the same directory as the script.
2. Open your target drawing application (e.g., MS Paint).
3. Select your drawing tool, brush size, and color(preferably darker colours).
4. Adjust the coordinates in the script if necessary:
   * `canvas_origin_x`: Horizontal starting pixel.
   * `canvas_origin_y`: Vertical starting pixel.
   * `target_size`: Maximum boundary grid size (defaults to 50x50 pixels).

## Usage

Run the script from your terminal:

```bash
python autodraw.py
```

After launching, you will have a **5-second countdown** to switch windows and bring your drawing canvas to the foreground.

## ⚠️ Emergency Stop (Kill Switch)

If the cursor behaves erratically or you need to stop drawing immediately, **forcefully move your mouse cursor to the absolute top-left corner of your screen (coordinate 0,0)**. This triggers `pyautogui.FAILSAFE` and aborts execution immediately.
