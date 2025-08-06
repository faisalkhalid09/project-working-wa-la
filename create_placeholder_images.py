"""
Simple script to create placeholder thumbnail images for portfolio entries.
Run this to generate sample images for testing the portfolio.
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_placeholder_image(filename, title, color, size=(400, 250)):
    """Create a placeholder image with title text"""
    # Create image with solid color background
    img = Image.new('RGB', size, color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a nice font, fallback to default if not available
    try:
        font = ImageFont.truetype("arial.ttf", 24)
        small_font = ImageFont.truetype("arial.ttf", 16)
    except:
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 24)
            small_font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 16)
        except:
            font = ImageFont.load_default()
            small_font = ImageFont.load_default()
    
    # Calculate text position for centering
    text_bbox = draw.textbbox((0, 0), title, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    x = (size[0] - text_width) // 2
    y = (size[1] - text_height) // 2 - 20
    
    # Draw title text
    draw.text((x, y), title, fill='white', font=font)
    
    # Draw "Portfolio Thumbnail" subtitle
    subtitle = "Portfolio Thumbnail"
    subtitle_bbox = draw.textbbox((0, 0), subtitle, font=small_font)
    subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
    subtitle_x = (size[0] - subtitle_width) // 2
    draw.text((subtitle_x, y + 40), subtitle, fill=(255, 255, 255, 200), font=small_font)
    
    # Save image
    img.save(f'static/images/{filename}')
    print(f"Created {filename}")

def main():
    """Create all placeholder images"""
    
    # Ensure directory exists
    os.makedirs('static/images', exist_ok=True)
    
    # Define placeholder images with colors
    placeholders = [
        ("project-maid-thumb.jpg", "M-AI-D", (52, 152, 219)),  # Blue
        ("thrils-thumb.jpg", "THRILS", (155, 89, 182)),        # Purple
        ("smart-or-thumb.jpg", "SMART OR", (46, 204, 113)),    # Green
        ("ktp-nlp-thumb.jpg", "KTP NLP", (230, 126, 34)),      # Orange
        ("renishaw-encoder-thumb.jpg", "Renishaw", (231, 76, 60)),  # Red
        ("agri-drone-thumb.jpg", "AgriDrone", (241, 196, 15)), # Yellow
        ("ar-maintenance-thumb.jpg", "AR Training", (26, 188, 156)), # Teal
        ("robot-surgery-thumb.jpg", "Robot Surgery", (142, 68, 173)), # Dark Purple
        ("placeholder-thumb.jpg", "Placeholder", (149, 165, 166))  # Grey
    ]
    
    # Create each placeholder
    for filename, title, color in placeholders:
        create_placeholder_image(filename, title, color)
        
        # Create blurred version for NDA content
        if filename != 'placeholder-thumb.jpg':
            blurred_filename = filename.replace('.jpg', '_blurred.jpg')
            darker_color = tuple(max(0, c - 40) for c in color)
            create_placeholder_image(blurred_filename, f"{title} [NDA]", darker_color)
    
    print("\n✅ All placeholder images created successfully!")
    print("📁 Images saved to: static/images/")
    print("\n💡 Replace these placeholder images with actual project screenshots")
    print("   for the best visual impact.")

if __name__ == "__main__":
    main()
