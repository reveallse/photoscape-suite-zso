import os
import sys
from PIL import Image

def resize_image(input_path, output_path, size, output_format):
    """Resizes an image to the specified size and saves it to the output path."""
    try:
        with Image.open(input_path) as img:
            # Convert RGBA to RGB for JPEG format
            if output_format.lower() in ['jpg', 'jpeg'] and img.mode in ('RGBA', 'LA', 'P'):
                # Create a white background
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            
            img = img.resize(size, Image.Resampling.LANCZOS)
            img.save(output_path, format=output_format.upper())
            print(f"Resized and saved: {output_path}")
    except Exception as e:
        print(f"Error processing {input_path}: {e}")

def batch_resize_images(input_dir, output_dir, width, height, output_format):
    """Batch resizes all images in a specified directory."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for filename in os.listdir(input_dir):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
            input_path = os.path.join(input_dir, filename)
            output_filename = f"{os.path.splitext(filename)[0]}_resized.{output_format}"
            output_path = os.path.join(output_dir, output_filename)
            
            resize_image(input_path, output_path, (width, height), output_format)

def main():
    """Main function to handle user input and run the batch resize."""
    if len(sys.argv) != 6:
        print("Usage: python batch_resizer.py <input_directory> <output_directory> <width> <height> <output_format>")
        sys.exit(1)

    input_dir = sys.argv[1]
    output_dir = sys.argv[2]
    try:
        width = int(sys.argv[3])
        height = int(sys.argv[4])
    except ValueError:
        print("Width and height must be integers.")
        sys.exit(1)

    output_format = sys.argv[5].lower()
    if output_format not in ['png', 'jpg', 'jpeg', 'gif', 'bmp']:
        print("Output format must be one of: png, jpg, jpeg, gif, bmp")
        sys.exit(1)

    batch_resize_images(input_dir, output_dir, width, height, output_format)

if __name__ == "__main__":
    main()

# TODO: Add support for command line options (e.g., using argparse)
# TODO: Implement logging instead of print statements for better traceability
# TODO: Add more image processing options (e.g., quality for jpgs)
# TODO: Handle potential memory issues with large images
# TODO: Provide a GUI option for non-technical users
