import sys
from PIL import Image
import cv2
from rich.console import Console
from rich.text import Text

# Character ramp from sparse (bright) to dense (dark)
ASCII_CHARS = ".:-=+*#%@"  # 10 characters covering 0-255 brightness

def resize_image(image, new_width=100):
    """Resize image maintaining aspect ratio"""
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(new_width * aspect_ratio * 0.55)  # 0.55 compensates for character aspect ratio
    return image.resize((new_width, new_height))

def map_pixel_to_char(pixel_value):
    """Map grayscale pixel value (0-255) to ASCII character"""
    num_chars = len(ASCII_CHARS)
    # Scale pixel value to index in ASCII_CHARS
    index = min(int(pixel_value * num_chars / 256), num_chars - 1)
    return ASCII_CHARS[index]

def convert_frame_to_ascii(frame, width=100):
    """Convert an OpenCV frame to ASCII art"""
    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Convert to PIL Image
    pil_image = Image.fromarray(rgb_frame)
    
    # Process image
    resized_image = resize_image(pil_image, width)
    grayscale_image = resized_image.convert('L')
    
    # Get pixel data
    color_pixels = list(resized_image.getdata())
    gray_pixels = list(grayscale_image.getdata())
    width, height = resized_image.size
    
    # Build ASCII art string with color
    console = Console()
    ascii_art = Text()
    
    for i in range(height):
        for j in range(width):
            idx = i * width + j
            char = map_pixel_to_char(gray_pixels[idx])
            
            # Get RGB color from original image
            if isinstance(color_pixels[idx], int):
                # Grayscale image
                r = g = b = color_pixels[idx]
            else:
                # Color image (RGB or RGBA)
                r, g, b = color_pixels[idx][:3]
            
            # Add character with color
            ascii_art.append(char, style=f"rgb({r},{g},{b})")
        ascii_art.append("\n")
    
    return ascii_art

def webcam_ascii():
    """Capture webcam feed and convert to real-time ASCII art"""
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return
    
    console = Console()
    
    try:
        while True:
            # Capture frame-by-frame
            ret, frame = cap.read()
            
            if not ret:
                print("Error: Failed to capture frame")
                break
            
            # Convert frame to ASCII art
            ascii_art = convert_frame_to_ascii(frame)
            
            # Clear console and display new frame
            console.clear()
            console.print(ascii_art)
            
            # Break loop on 'q' key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        # Release the capture
        cap.release()
        cv2.destroyAllWindows()

def main():
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv[0]} <image_path|--webcam>")
        return

    if sys.argv[1] == "--webcam":
        webcam_ascii()
        return

    image_path = sys.argv[1]

    try:
        image = Image.open(image_path)
    except FileNotFoundError:
        print(f"Error: File not found at '{image_path}'")
        return
    except Exception as e:
        print(f"Error opening image: {e}")
        return

    # Process image
    resized_image = resize_image(image)
    grayscale_image = resized_image.convert('L')
    
    # Get pixel data
    color_pixels = list(resized_image.getdata())
    gray_pixels = list(grayscale_image.getdata())
    width, height = resized_image.size
    
    # Create console for rich output
    console = Console()
    
    # Build and print colored ASCII art
    ascii_art = Text()
    for i in range(height):
        for j in range(width):
            idx = i * width + j
            char = map_pixel_to_char(gray_pixels[idx])
            
            # Get RGB color from original image
            if isinstance(color_pixels[idx], int):
                # Grayscale image
                r = g = b = color_pixels[idx]
            else:
                # Color image (RGB or RGBA)
                r, g, b = color_pixels[idx][:3]
            
            # Add character with color
            ascii_art.append(char, style=f"rgb({r},{g},{b})")
        ascii_art.append("\n")
    
    console.print(ascii_art)

if __name__ == "__main__":
    main()