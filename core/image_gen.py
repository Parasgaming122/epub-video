from PIL import Image, ImageDraw, ImageFont
import os
import re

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

def create_player_image(output_path, title, subtitle, bg_image_path=None, size=(1280, 720), settings=None):
    """
    Creates a premium "media player" style image with text and UI elements.
    
    Args:
        output_path (str): Path to save the image.
        title (str): Main title (e.g., Novel Name).
        subtitle (str): Subtitle (e.g., Chapter No and Title).
        bg_image_path (str): Path to background image (optional).
        size (tuple): Image dimensions.
        settings (dict): UI settings (colors, sizes).
    """
    if settings is None:
        settings = {}
        
    # Load UI settings with defaults
    card_w = settings.get('card_width', 600)
    card_h = settings.get('card_height', 400)
    card_bg_color = settings.get('card_bg_color', '#ffffff')
    text_color = settings.get('text_color', '#000000')
    progress_color = settings.get('progress_color', '#4a4a4a')
    
    # 1. Load or create background
    if bg_image_path and os.path.exists(bg_image_path):
        try:
            img = Image.open(bg_image_path).resize(size)
        except Exception as e:
            print(f"Error loading background image: {e}")
            img = Image.new('RGB', size, color='black')
    else:
        img = Image.new('RGB', size, color='black')
        
    # We need RGBA to draw semi-transparent shapes
    img = img.convert('RGBA')
    draw = ImageDraw.Draw(img)
    
    # 2. Draw card
    # Center a card
    card_x = (size[0] - card_w) // 2
    card_y = (size[1] - card_h) // 2
    
    # Convert hex to RGBA for transparency
    from PIL import ImageColor
    try:
        rgb = ImageColor.getrgb(card_bg_color)
        fill_color = (rgb[0], rgb[1], rgb[2], 220) # 220 is alpha for transparency
    except Exception as e:
        print(f"Error parsing color {card_bg_color}: {e}")
        fill_color = (255, 255, 255, 220)
        
    # Draw rounded rectangle for card
    card_xy = [card_x, card_y, card_x + card_w, card_y + card_h]
    try:
        draw.rounded_rectangle(card_xy, radius=20, fill=fill_color)
    except AttributeError:
        # Fallback to normal rectangle if rounded is not supported
        draw.rectangle(card_xy, fill=fill_color)
    
    # 3. Draw Text
    try:
        font_title = ImageFont.truetype("arial.ttf", 40)
        font_sub = ImageFont.truetype("arial.ttf", 25)
    except IOError:
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        
    # Draw Title (Novel Name)
    draw.text((card_x + 50, card_y + 50), title, fill=text_color, font=font_title)
    
    # Draw Subtitle (Ch No & Title)
    # Remove "(Part X)" if present as requested by user
    clean_subtitle = re.sub(r'\(Part \d+\)', '', subtitle).strip()
    draw.text((card_x + 50, card_y + 110), clean_subtitle, fill=text_color, font=font_sub)
    
    # 4. Draw Progress Bar
    bar_x = card_x + 50
    bar_y = card_y + (card_h // 2) - 20 # Relative to card height
    bar_w = card_w - 100
    bar_h = 6
    
    # Background line
    try:
        draw.rounded_rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], radius=3, fill="#D3D3D3")
        # Progress line (simulated 30% progress)
        draw.rounded_rectangle([bar_x, bar_y, bar_x + bar_w // 3, bar_y + bar_h], radius=3, fill=progress_color)
    except AttributeError:
        draw.rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], fill="#D3D3D3")
        draw.rectangle([bar_x, bar_y, bar_x + bar_w // 3, bar_y + bar_h], fill=progress_color)
    
    # 5. Draw simple shapes for controls
    # Play button (circle + triangle)
    play_center_x = card_x + card_w // 2
    play_center_y = card_y + card_h - 100 # Relative to card height
    play_radius = 35
    
    # Circle
    draw.ellipse([play_center_x - play_radius, play_center_y - play_radius, 
                  play_center_x + play_radius, play_center_y + play_radius], 
                 outline=text_color, width=3)
                 
    # Triangle (Play symbol)
    tri_points = [
        (play_center_x - 10, play_center_y - 15),
        (play_center_x - 10, play_center_y + 15),
        (play_center_x + 15, play_center_y)
    ]
    draw.polygon(tri_points, fill=text_color)
    
    # Prev symbol
    prev_x = play_center_x - 100
    draw.polygon([(prev_x, play_center_y), (prev_x + 15, play_center_y - 10), (prev_x + 15, play_center_y + 10)], fill=text_color)
    draw.line([(prev_x, play_center_y - 10), (prev_x, play_center_y + 10)], fill=text_color, width=3)
    
    # Next symbol
    next_x = play_center_x + 100
    draw.polygon([(next_x, play_center_y), (next_x - 15, play_center_y - 10), (next_x - 15, play_center_y + 10)], fill=text_color)
    draw.line([(next_x, play_center_y - 10), (next_x, play_center_y + 10)], fill=text_color, width=3)
    
    # Convert back to RGB for saving
    img = img.convert('RGB')
    img.save(output_path)
    print(f"Player image created: {output_path}")
    return True

if __name__ == "__main__":
    print("Image generator module loaded.")
