import time
import os
import pyautogui
from PIL import Image

# Emergency Kill Switch: Jerk your mouse cursor to the absolute top-left corner of your screen to abort
pyautogui.FAILSAFE = True

# Speeds up drawing execution delay (seconds between mouse actions)
pyautogui.PAUSE = 0.001 

def parse_and_draw(image_path, start_x, start_y, target_size=50):
    if not os.path.exists(image_path):
        print(f"❌ Target image source path not found: {image_path}")
        print("Please place a 'logo.png' image file in this directory.")
        return

    # Open target file and convert to 1-bit black/white pixels (dithered silhouette mapping)
    img = Image.open(image_path).convert("1")
    img.thumbnail((target_size, target_size)) 
    width, height = img.size
    
    print("⏳ Arming mouse injection drivers... Open your canvas app now!")
    for i in range(5, 0, -1):
        print(f"Starting in {i}...")
        time.sleep(1)
        
    print("🚀 Drawing sequence initialized.")
    
    # Nested loops mapping spatial grid elements to peripheral display targets
    for y in range(height):
        for x in range(width):
            pixel = img.getpixel((x, y))
            
            # Pixel value '0' represents structural black lines in a 1-bit image matrix
            if pixel == 0:
                target_x = start_x + x * 4
                target_y = start_y + y * 4
                
                # Perform an instantaneous virtual canvas stroke
                pyautogui.moveTo(target_x, target_y)
                pyautogui.dragTo(target_x + 2, target_y, duration=0.0, button='left')
                
    print("🏁 Drawing complete!")

if __name__ == "__main__":
    # Place any small test image (e.g., 'logo.png') in your project folder
    image_target = "logo.png"
    
    # Canvas Starting Coordinates: Center-left portion of an average screen mesh layout
    canvas_origin_x = 500
    canvas_origin_y = 400
    
    parse_and_draw(image_target, canvas_origin_x, canvas_origin_y)
    