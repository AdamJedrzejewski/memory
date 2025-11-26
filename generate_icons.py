"""
Pixel-art icon generator for Retro Memory game
Generates simple 32x32 pixel-art style icons
"""

from PIL import Image, ImageDraw
import os

# Create output directory
output_dir = "assets/images"
os.makedirs(output_dir, exist_ok=True)

def create_pixel_art(size=32):
    """Create base image with pixel grid"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    return img, draw

def draw_apple(size=32):
    img, draw = create_pixel_art(size)
    # Red apple body
    draw.ellipse([6, 8, 26, 28], fill='#E74C3C')
    # Highlight
    draw.ellipse([8, 10, 14, 16], fill='#FF6B6B')
    # Brown stem
    draw.rectangle([14, 4, 18, 10], fill='#8B4513')
    # Green leaf
    draw.ellipse([18, 4, 24, 10], fill='#2ECC71')
    return img

def draw_bread(size=32):
    img, draw = create_pixel_art(size)
    # Brown bread loaf
    draw.rounded_rectangle([6, 10, 26, 26], radius=4, fill='#D4A574')
    # Top crust
    draw.ellipse([6, 8, 26, 18], fill='#C19A6B')
    # Darker bottom
    draw.ellipse([10, 22, 22, 28], fill='#A67C52')
    return img

def draw_cheese(size=32):
    img, draw = create_pixel_art(size)
    # Yellow cheese wedge
    points = [(6, 26), (26, 26), (26, 10), (6, 16)]
    draw.polygon(points, fill='#F4D03F')
    # Holes
    draw.ellipse([10, 16, 14, 20], fill='#F39C12')
    draw.ellipse([18, 18, 22, 22], fill='#F39C12')
    return img

def draw_milk(size=32):
    img, draw = create_pixel_art(size)
    # White milk carton
    draw.rectangle([10, 8, 22, 26], fill='#ECF0F1')
    # Red top
    draw.polygon([(10, 8), (16, 4), (22, 8)], fill='#E74C3C')
    # Blue label
    draw.rectangle([12, 14, 20, 20], fill='#3498DB')
    return img

def draw_carrot(size=32):
    img, draw = create_pixel_art(size)
    # Orange carrot body
    points = [(16, 26), (12, 12), (20, 12)]
    draw.polygon(points, fill='#E67E22')
    # Green top
    draw.line([(14, 12), (12, 6)], fill='#27AE60', width=2)
    draw.line([(16, 12), (16, 4)], fill='#27AE60', width=2)
    draw.line([(18, 12), (20, 6)], fill='#27AE60', width=2)
    return img

def draw_banana(size=32):
    img, draw = create_pixel_art(size)
    # Yellow banana
    draw.arc([8, 12, 24, 24], start=180, end=360, fill='#F1C40F', width=6)
    # Brown spots
    draw.ellipse([10, 16, 12, 18], fill='#8B4513')
    draw.ellipse([18, 18, 20, 20], fill='#8B4513')
    return img

def draw_fish(size=32):
    img, draw = create_pixel_art(size)
    # Blue fish body
    draw.ellipse([8, 12, 22, 20], fill='#3498DB')
    # Tail
    points = [(22, 16), (28, 12), (28, 20)]
    draw.polygon(points, fill='#2980B9')
    # Eye
    draw.ellipse([10, 14, 12, 16], fill='#FFFFFF')
    draw.ellipse([10, 14, 11, 15], fill='#000000')
    return img

def draw_cake(size=32):
    img, draw = create_pixel_art(size)
    # Pink cake layers
    draw.rectangle([8, 18, 24, 24], fill='#FADBD8')
    draw.rectangle([10, 14, 22, 18], fill='#F5B7B1')
    # Red cherry on top
    draw.ellipse([14, 10, 18, 14], fill='#E74C3C')
    # White frosting lines
    draw.line([(8, 18), (24, 18)], fill='#FFFFFF', width=1)
    return img

def draw_cat(size=32):
    img, draw = create_pixel_art(size)
    # Orange cat body
    draw.ellipse([8, 14, 24, 26], fill='#E67E22')
    # Head
    draw.ellipse([10, 8, 22, 18], fill='#E67E22')
    # Ears
    points = [(10, 10), (12, 6), (14, 10)]
    draw.polygon(points, fill='#E67E22')
    points = [(18, 10), (20, 6), (22, 10)]
    draw.polygon(points, fill='#E67E22')
    # Eyes
    draw.ellipse([13, 12, 15, 14], fill='#27AE60')
    draw.ellipse([17, 12, 19, 14], fill='#27AE60')
    return img

def draw_dog(size=32):
    img, draw = create_pixel_art(size)
    # Brown dog body
    draw.ellipse([8, 16, 24, 26], fill='#8B4513')
    # Head
    draw.ellipse([10, 10, 22, 20], fill='#A0522D')
    # Floppy ears
    draw.ellipse([8, 12, 12, 20], fill='#8B4513')
    draw.ellipse([20, 12, 24, 20], fill='#8B4513')
    # Eyes
    draw.ellipse([13, 14, 15, 16], fill='#000000')
    draw.ellipse([17, 14, 19, 16], fill='#000000')
    # Nose
    draw.ellipse([15, 17, 17, 18], fill='#000000')
    return img

def draw_bird(size=32):
    img, draw = create_pixel_art(size)
    # Blue bird body
    draw.ellipse([10, 12, 22, 22], fill='#3498DB')
    # Head
    draw.ellipse([16, 8, 24, 16], fill='#5DADE2')
    # Beak
    points = [(24, 12), (28, 12), (26, 14)]
    draw.polygon(points, fill='#F39C12')
    # Eye
    draw.ellipse([20, 10, 22, 12], fill='#000000')
    # Wing
    draw.ellipse([12, 14, 18, 20], fill='#2980B9')
    return img

def draw_cow(size=32):
    img, draw = create_pixel_art(size)
    # White cow body
    draw.ellipse([6, 14, 26, 26], fill='#FFFFFF')
    # Head
    draw.ellipse([12, 8, 24, 18], fill='#F8F9F9')
    # Black spots
    draw.ellipse([8, 16, 14, 22], fill='#000000')
    draw.ellipse([18, 18, 24, 24], fill='#000000')
    # Horns
    draw.arc([12, 6, 16, 10], start=180, end=270, fill='#BDC3C7', width=2)
    draw.arc([20, 6, 24, 10], start=270, end=360, fill='#BDC3C7', width=2)
    return img

def draw_horse(size=32):
    img, draw = create_pixel_art(size)
    # Brown horse body
    draw.ellipse([6, 16, 22, 26], fill='#8B4513')
    # Head
    draw.ellipse([18, 10, 26, 20], fill='#A0522D')
    # Mane
    draw.polygon([(18, 10), (16, 8), (18, 14)], fill='#654321')
    # Eye
    draw.ellipse([22, 14, 24, 16], fill='#000000')
    # Legs
    draw.rectangle([8, 24, 10, 28], fill='#654321')
    draw.rectangle([12, 24, 14, 28], fill='#654321')
    return img

def draw_frog(size=32):
    img, draw = create_pixel_art(size)
    # Green frog body
    draw.ellipse([8, 14, 24, 26], fill='#2ECC71')
    # Head
    draw.ellipse([6, 10, 26, 20], fill='#27AE60')
    # Eyes
    draw.ellipse([8, 8, 14, 14], fill='#F1C40F')
    draw.ellipse([10, 10, 12, 12], fill='#000000')
    draw.ellipse([18, 8, 24, 14], fill='#F1C40F')
    draw.ellipse([20, 10, 22, 12], fill='#000000')
    return img

def draw_bear(size=32):
    img, draw = create_pixel_art(size)
    # Brown bear body
    draw.ellipse([6, 16, 26, 28], fill='#8B4513')
    # Head
    draw.ellipse([8, 8, 24, 22], fill='#A0522D')
    # Ears
    draw.ellipse([6, 6, 12, 12], fill='#8B4513')
    draw.ellipse([20, 6, 26, 12], fill='#8B4513')
    # Snout
    draw.ellipse([12, 16, 20, 22], fill='#D2B48C')
    # Nose
    draw.ellipse([14, 18, 18, 20], fill='#000000')
    return img

def draw_elephant(size=32):
    img, draw = create_pixel_art(size)
    # Gray elephant body
    draw.ellipse([6, 14, 26, 28], fill='#95A5A6')
    # Head
    draw.ellipse([10, 10, 24, 22], fill='#BDC3C7')
    # Trunk
    draw.arc([14, 18, 20, 28], start=0, end=180, fill='#95A5A6', width=4)
    # Ear
    draw.ellipse([6, 12, 14, 22], fill='#7F8C8D')
    # Eye
    draw.ellipse([16, 14, 18, 16], fill='#000000')
    # Tusk
    draw.arc([12, 20, 16, 26], start=90, end=180, fill='#FFFFFF', width=2)
    return img

# Generate all icons
icons = {
    'apple.png': draw_apple,
    'bread.png': draw_bread,
    'cheese.png': draw_cheese,
    'milk.png': draw_milk,
    'carrot.png': draw_carrot,
    'banana.png': draw_banana,
    'fish.png': draw_fish,
    'cake.png': draw_cake,
    'cat.png': draw_cat,
    'dog.png': draw_dog,
    'bird.png': draw_bird,
    'cow.png': draw_cow,
    'horse.png': draw_horse,
    'frog.png': draw_frog,
    'bear.png': draw_bear,
    'elephant.png': draw_elephant
}

print("Generating pixel-art icons...")
for filename, draw_func in icons.items():
    img = draw_func(32)
    filepath = os.path.join(output_dir, filename)
    img.save(filepath)
    print(f"Created {filename}")

print(f"\nAll {len(icons)} icons generated successfully in {output_dir}/")
