import sys
from PIL import Image

# TODO: Define your character ramp
ASCII_CHARS = ".:-=+*#%@"  # 10 characters covering 0-255 brightness

def resize_and_grayscale(image, new_width=100):
    """Resize image maintaining aspect ratio and convert to grayscale"""
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(new_width * aspect_ratio * 0.55)  # 0.55 compensates for character aspect ratio
    return image.resize((new_width, new_height)).convert('L')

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
    grayscale_image = resize_and_grayscale(image)
    pixels = list(grayscale_image.getdata())
    width, height = grayscale_image.size
    
    # Build ASCII art string
    ascii_art = ""
    for i in range(height):
        line = "".join(map_pixel_to_char(pixels[i * width + j]) for j in range(width))
        ascii_art += line + "\n"
    
    print(ascii_art)
    # --- Your main logic will go here ---
    # 1. Resize and convert the image
    # 2. Get the pixel data
    # 3. Build the ASCII string
    # 4. Print the final art
    
    print("ASCII Art generation is ready to be built!")


if __name__ == "__main__":
    main()