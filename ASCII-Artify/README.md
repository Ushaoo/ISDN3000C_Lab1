# ASCII Artify - Terminal Art Generator

## Project Overview

ASCII Artify is an innovative Python tool that transforms ordinary images and real-time camera feeds into beautiful ASCII character art. This project combines computer vision with terminal rendering technologies to deliver a unique visual experience.

## Core Features

### 🎨 Image to ASCII Art Conversion
- Supports common image formats (JPG, PNG, BMP, etc.)
- Intelligent grayscale conversion and character mapping
- High-fidelity output preserving original image colors
- Customizable character density and styles

### 📷 Real-time Camera ASCII Stream
- Live camera feed capture
- Dynamic ASCII art generation
- Support for both color and monochrome modes
- Smooth real-time rendering performance

### 🎯 Smart Features
- Automatic aspect ratio correction (considering terminal character proportions)
- Multi-level brightness mapping algorithms
- Custom character set support
- Cross-platform compatibility

## Technology Stack

- **Pillow** - Image processing and format conversion
- **OpenCV** - Real-time video stream capture and processing
- **Rich** - Terminal colored output and beautification
- **NumPy** - Efficient pixel data processing (optional enhancement)

## Use Cases

1. **Creative Display** - Transform photos into unique ASCII artworks
2. **Terminal Beautification** - Add visual elements to command-line tools
3. **Educational Demonstration** - Showcase image processing and computer vision principles
4. **Real-time Monitoring** - Video stream visualization in low-bandwidth environments
5. **Artistic Creation** - Digital art and procedural generation tool

## Key Highlights

✨ **Real-time Performance** - Efficient algorithms ensure smooth live conversion
🎨 **True Color Support** - Preserve original colors using Rich library
🔧 **Highly Customizable** - Adjustable character sets, width, and styles
📦 **Lightweight Dependencies** - Minimal third-party library requirements
🐍 **Python Native** - Pure Python implementation, easy to understand and extend

# Setup Instructions

## Install Dependencies
```bash
pip install -r requirements.txt
```
## Save the photo
Under the assets folder

## Run the ordinary images tool
**python main.py assets/ + filename**

### Example
```bash
python main.py assets/hkust-logo.jpeg 

```

## Run the webcam tool

```bash
python webcam.py --webcam
```