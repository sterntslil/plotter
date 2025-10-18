import cv2
import numpy as np
import sys
from tkinter import Tk
from tkinter import messagebox
from tkinter.filedialog import askopenfilename

root = Tk()
root.withdraw()  

# --- Introduction Message
messagebox.showinfo(
    "Image to Plotter Commands",
    "Welcome to the Image to Plotter Commands Converter!\n\n"
    "This program does the following:\n"
    "1. Loads an image you select\n"
    "2. Converts it to black and white\n"
    "3. Finds all black pixels\n"
    "4. Generates movement commands for the plotter\n"
    "5. Saves the commands to a text file\n\n"
    "Supported file types:\n"
    "• PNG\n"
    "• JPG/JPEG\n"
    "• BMP\n\n"
    "Tip: Use simple drawings for best results!"
)

# --- Step 1: Open file chooser 
Tk().withdraw() 
image_path = askopenfilename(
    title="Select image file",
    filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")]
)

# --- Step 2: Load the selected image 
try:
    file_bytes = np.fromfile(image_path, dtype=np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_GRAYSCALE)
except Exception as e:
    print(f"An error occurred while reading the file: {e}")
    sys.exit()

# --- Step 3: Convert the image to black and white 
_, binary_image = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY_INV)

# --- Step 4: Find black pixel coordinates 
points = np.column_stack(np.where(binary_image > 0))
points = points[np.argsort(points[:, 0])]

# --- Step 5: create movement commands
commands = ["PEN UP"]
for (y, x) in points[::3]:
    commands.append(f"MOVE X{x} Y{y}")
    commands.append("PEN DOWN")
    commands.append("PEN UP")
commands.append("FINISH")

# --- Step 6: Save to file 
with open("plotter_commands_output.txt", "w") as f:
    for cmd in commands:
        f.write(cmd + "\n")

#--- Completion Message
print("Plotter commands created successfully in plotter_commands_output.txt")
print("Run plotter_simulator.py to test the result.")