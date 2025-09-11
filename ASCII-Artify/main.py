import sys
from PIL import Image
from rich.console import Console
from rich.text import Text

# TODO: Define your character ramp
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

def main():
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv} <image_path>")
        return

    image_path = sys.argv[1]
    
    try:
        image = Image.open(image_path)
    except FileNotFoundError:
        print(f"Error: File not found at '{image_path}'")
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
    for i in range(height):
        line_text = Text()
        for j in range(width):
            idx = i * width + j
            char = map_pixel_to_char(gray_pixels[idx])
            
            # Get RGB color from original image
            r, g, b = color_pixels[idx][:3]  # Handle RGBA images
            
            # Add character with color to the line
            line_text.append(char, style=f"rgb({r},{g},{b})")
        
        # Print the line
        console.print(line_text)
    
    print("ASCII Art generation is ready to be built!")


if __name__ == "__main__":
    main()