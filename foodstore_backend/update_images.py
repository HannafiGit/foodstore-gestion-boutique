#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodstore.settings')
django.setup()

from foodstore.store.models import Product
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw
import io

def create_product_image(product_name, product_code):
    products_config = {
        'FRUIT001': {'name': 'Banane', 'bg': (240, 240, 200), 'main_color': (255, 200, 0), 'shape': 'banana'},
        'FRUIT002': {'name': 'Mangue', 'bg': (240, 230, 200), 'main_color': (255, 150, 0), 'shape': 'mango'},
        'FRUIT003': {'name': 'Orange', 'bg': (240, 240, 200), 'main_color': (255, 140, 0), 'shape': 'circle'},
        'FRUIT004': {'name': 'Papaye', 'bg': (245, 235, 220), 'main_color': (255, 100, 50), 'shape': 'oval'},
        'VEG001': {'name': 'Tomate', 'bg': (245, 245, 240), 'main_color': (220, 20, 60), 'shape': 'circle'},
        'VEG002': {'name': 'Oignon', 'bg': (245, 245, 240), 'main_color': (200, 150, 80), 'shape': 'circle'},
        'VEG003': {'name': 'Ail', 'bg': (250, 250, 245), 'main_color': (240, 230, 200), 'shape': 'bulb'},
        'VEG004': {'name': 'Chou', 'bg': (240, 245, 240), 'main_color': (50, 150, 50), 'shape': 'circle'},
        'DAIRY001': {'name': 'Lait frais 1L', 'bg': (245, 245, 245), 'main_color': (200, 200, 220), 'shape': 'bottle'},
        'DAIRY002': {'name': 'Fromage blanc', 'bg': (248, 248, 248), 'main_color': (240, 240, 240), 'shape': 'box'},
        'DAIRY003': {'name': 'Yaourt nature 500ml', 'bg': (250, 248, 245), 'main_color': (255, 250, 200), 'shape': 'cup'},
        'MEAT001': {'name': 'Poulet fermier 1kg', 'bg': (245, 240, 240), 'main_color': (210, 150, 100), 'shape': 'meat'},
        'MEAT002': {'name': 'Poisson frais', 'bg': (240, 245, 245), 'main_color': (180, 200, 220), 'shape': 'fish'},
        'MEAT003': {'name': 'Bœuf haché', 'bg': (245, 240, 240), 'main_color': (180, 100, 80), 'shape': 'meat'},
        'BREAD001': {'name': 'Pain baguette', 'bg': (248, 245, 240), 'main_color': (210, 180, 140), 'shape': 'bread'},
        'BREAD002': {'name': 'Croissant', 'bg': (250, 248, 245), 'main_color': (220, 180, 120), 'shape': 'croissant'},
        'BREAD003': {'name': 'Gâteau au chocolat', 'bg': (245, 242, 240), 'main_color': (120, 80, 40), 'shape': 'cake'},
        'DRINK001': {'name': 'Jus d\'orange 1L', 'bg': (245, 245, 240), 'main_color': (255, 160, 50), 'shape': 'bottle'},
        'DRINK002': {'name': 'Eau minérale 1.5L', 'bg': (245, 248, 250), 'main_color': (100, 200, 255), 'shape': 'bottle'},
        'DRINK003': {'name': 'Coca Cola 33cl', 'bg': (240, 240, 240), 'main_color': (180, 30, 30), 'shape': 'bottle'},
    }
    
    config = products_config.get(product_code, {'name': product_name, 'bg': (240, 240, 240), 'main_color': (150, 150, 150), 'shape': 'circle'})
    
    img = Image.new('RGB', (400, 400), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    draw.rectangle([(0, 0), (400, 400)], fill=config['bg'])
    
    # Ombre
    shadow_color = tuple(max(0, c - 30) for c in config['bg'])
    draw.ellipse([(50, 320), (350, 380)], fill=shadow_color)
    
    shape = config.get('shape', 'circle')
    main_color = config['main_color']
    light_color = tuple(min(255, c + 40) for c in main_color)
    dark_color = tuple(max(0, c - 40) for c in main_color)
    
    if shape == 'circle':
        draw.ellipse([(80, 80), (320, 320)], fill=main_color)
        draw.ellipse([(85, 85), (310, 310)], fill=light_color)
        draw.ellipse([(95, 95), (300, 300)], fill=main_color)
        draw.ellipse([(110, 110), (170, 170)], fill=light_color)
    elif shape == 'banana':
        points = [(80, 200), (120, 80), (180, 70), (240, 100), (280, 180), (250, 220), (180, 210), (120, 200)]
        draw.polygon(points, fill=main_color)
        draw.line([(120, 190), (260, 190)], fill=dark_color, width=2)
    elif shape == 'mango':
        draw.ellipse([(90, 100), (310, 300)], fill=main_color)
        draw.ellipse([(95, 105), (305, 295)], fill=light_color)
        draw.polygon([(180, 60), (200, 40), (220, 60)], fill=(50, 150, 50))
    elif shape == 'oval':
        draw.ellipse([(100, 120), (300, 320)], fill=main_color)
        draw.ellipse([(105, 125), (295, 315)], fill=light_color)
    elif shape == 'bulb':
        draw.ellipse([(120, 140), (280, 300)], fill=main_color)
    elif shape == 'bottle':
        draw.rectangle([(120, 100), (280, 300)], fill=main_color)
        draw.rectangle([(150, 80), (250, 110)], fill=dark_color)
        draw.rectangle([(145, 75), (255, 85)], fill=dark_color)
        draw.rectangle([(125, 110), (145, 250)], fill=light_color)
    elif shape == 'bread':
        draw.rectangle([(100, 150), (300, 250)], fill=main_color)
        for x in range(120, 300, 30):
            draw.line([(x, 140), (x + 20, 160)], fill=dark_color, width=2)
            draw.line([(x, 260), (x + 20, 280)], fill=dark_color, width=2)
    elif shape == 'croissant':
        draw.arc([(100, 100), (300, 300)], 0, 180, fill=main_color, width=60)
        for i in range(3):
            draw.line([(150 + i*40, 200), (160 + i*40, 250)], fill=dark_color, width=2)
    elif shape == 'cake':
        draw.rectangle([(80, 180), (320, 300)], fill=main_color)
        draw.rectangle([(85, 175), (315, 185)], fill=light_color)
        draw.ellipse([(140, 160), (160, 180)], fill=(255, 100, 100))
        draw.ellipse([(220, 160), (240, 180)], fill=(255, 100, 100))
    elif shape == 'meat':
        draw.rectangle([(90, 120), (310, 280)], fill=main_color)
        for i in range(5):
            draw.line([(100, 140 + i*30), (300, 150 + i*30)], fill=dark_color, width=1)
    elif shape == 'fish':
        body = [(100, 150), (250, 100), (300, 150), (250, 200), (100, 200)]
        draw.polygon(body, fill=main_color)
        draw.ellipse([(260, 130), (280, 150)], fill=(0, 0, 0))
        draw.ellipse([(268, 138), (272, 142)], fill=(255, 255, 255))
    elif shape == 'box':
        draw.rectangle([(100, 120), (300, 280)], fill=main_color)
        draw.rectangle([(105, 125), (295, 275)], fill=light_color)
    elif shape == 'cup':
        draw.ellipse([(110, 140), (290, 200)], fill=main_color)
        draw.rectangle([(110, 200), (290, 300)], fill=main_color)
        draw.ellipse([(110, 290), (290, 310)], fill=dark_color)
        draw.rectangle([(125, 210), (145, 280)], fill=light_color)
    
    draw.text((200, 350), product_name[:20], fill=(80, 80, 80), anchor='mm')
    
    img_io = io.BytesIO()
    img.save(img_io, format='PNG')
    img_io.seek(0)
    return img_io

count = 0
for product in Product.objects.all():
    img_io = create_product_image(product.name, product.code)
    image_filename = f'{product.code}.png'
    product.image.save(image_filename, ContentFile(img_io.read()), save=True)
    count += 1
    print(f'✓ Image réaliste ajoutée: {product.name}')

print(f'\n✅ {count} images réalistes mises à jour avec succès!')
