import numpy as np
import cv2
import re  # Used to read the text commands

# --- Constants ---
# The name of the file to read commands from
COMMAND_FILE = "plotter_commands_output.txt"
# The name of the image file to create
OUTPUT_IMAGE = "plotter_simulation_output.png"

print("Starting plotter simulation...")

try:
    
    # --- First Pass: Find Canvas Size ---
    # The script reads the file one time just to find the biggest X and Y.
    # This is needed to know how big the image should be.
    max_x = 0
    max_y = 0
    
    print(f"Scanning {COMMAND_FILE} to find image size...")
    with open(COMMAND_FILE, "r") as f:
        for line in f:
            # Only look at "MOVE" lines
            if line.startswith("MOVE"):
                # Use regex to find "MOVE X(number) Y(number)"
                match = re.search(r"MOVE X(\d+) Y(\d+)", line)
                if match:
                    # Get the X and Y numbers from the text
                    x = int(match.group(1))
                    y = int(match.group(2))
                    
                    # Check if this X or Y is the biggest one found
                    if x > max_x:
                        max_x = x
                    if y > max_y:
                        max_y = y

    # --- Create the Canvas (the blank image) ---
    
    # If no MOVE commands were found, use a small default size.
    if max_x == 0 or max_y == 0:
        print(f"Warning: No MOVE commands found in {COMMAND_FILE}")
        print("Using a default 100x100 size.")
        max_x = 100 
        max_y = 100

    # Add 100 pixels of padding (empty space) around the drawing
    canvas_height = max_y + 100
    canvas_width = max_x + 100

    print(f"Canvas size (with padding): Width={canvas_width}, Height={canvas_height}")

    # Create a blank, white image.
    # (height, width, 3) is for BGR color.
    # * 255 makes the color white.
    canvas = np.ones((canvas_height, canvas_width, 3), dtype=np.uint8) * 255

    
    # --- Second Pass: Draw on the Canvas ---
    print("Reading commands and drawing...")
    
    # These variables store the pen's current location
    current_x = 0
    current_y = 0
    
    # Read the command file again, from the beginning
    with open(COMMAND_FILE, "r") as f:
        for line in f:
            line = line.strip()  # Remove empty spaces or newlines

            # --- Check the command ---
            
            if line.startswith("MOVE"):
                # Find the X and Y numbers
                match = re.search(r"MOVE X(\d+) Y(\d+)", line)
                if match:
                    # Update the pen's location. Does not draw yet.
                    current_x = int(match.group(1))
                    current_y = int(match.group(2))
            
            elif line == "PEN DOWN":
                # This is the command to draw.
                # It draws a small black dot.
                # (current_x, current_y) is the location.
                # 1 is the size (radius) of the dot.
                # (0, 0, 0) is the color black.
                # -1 means fill the circle.
                cv2.circle(canvas, (current_x, current_y), 1, (0, 0, 0), -1) 
            
            elif line == "PEN UP":
                # This command does nothing in the simulation.
                # The pen is "lifted".
                pass
            
            elif line == "FINISH":
                # Stop reading the file
                print("FINISH command found.")
                break  # Exit the loop

    # --- Save and Show the Result ---

    # Save the canvas as an image file
    cv2.imwrite(OUTPUT_IMAGE, canvas)
    print(f"Simulation image saved to {OUTPUT_IMAGE}")

    # Show the image in a new window
    cv2.imshow("Plotter Simulation", canvas)
    print("Press any key to close this window...")
    
    # Wait for the user to press a key.
    # Without this, the window will close right away.
    cv2.waitKey(0) 
    
    # Close the image window
    cv2.destroyAllWindows() 

# --- Error Handling ---
except FileNotFoundError:
    print(f"Error: The file {COMMAND_FILE} was not found.")
except Exception as e:
    # Catch any other error
    print(f"An error happened: {e}")