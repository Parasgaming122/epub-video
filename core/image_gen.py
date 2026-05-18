from PIL import Image, ImageDraw, ImageFont
import os

def create_fallback_image(output_path, title, subtitle=None, size=(1280, 720), bg_color="black", text_color="white"):
    """
    Creates a static image with text on a solid background to use as a video frame.
    
    Args:
        output_path (str): Path to save the image.
        title (str): Main text (e.g., Chapter Title).
        subtitle (str): Subtext (e.g., Novel Name).
        size (tuple): Image dimensions (width, height).
        bg_color (str): Background color name or hex.
        text_color (str): Text color name or hex.
    """
    # Create image
    img = Image.new('RGB', size, color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Try to load a standard font, fallback to default
    font_large = None
    font_small = None
    
    try:
        # On Windows, arial.ttf is usually available
        font_large = ImageFont.truetype("arial.ttf", 60)
        font_small = ImageFont.truetype("arial.ttf", 30)
    except IOError:
        print("Arial font not found, falling back to default small font.")
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
        
    # Draw text (simple positioning)
    # Centering logic would be nice, but keeping it simple for speed
    y_position = size[1] // 3
    
    # Draw subtitle (Novel Name) first if provided
    if subtitle:
        draw.text((100, y_position - 50), subtitle, fill=text_color, font=font_small)
        
    # Draw title (Chapter)
    draw.text((100, y_position), title, fill=text_color, font=font_large)
    
    # Save image
    img.save(output_path)
    print(f"Fallback image created: {output_path}")
    return True

if __name__ == "__main__":
    print("Image generator module loaded.")
