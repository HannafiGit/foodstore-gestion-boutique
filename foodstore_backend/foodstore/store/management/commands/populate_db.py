from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal
from foodstore.store.models import (
    Category, Product, Customer, Order, OrderItem,
    Invoice, Payment, Inventory
)
import random
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw
import io

def create_product_image(product_name, product_code):
    """Crée une image PNG réaliste pour un produit"""
    
    # Définir les caractéristiques par produit
    products_config = {
        # Fruits
        'FRUIT001': {'name': 'Banane', 'bg': (240, 240, 200), 'main_color': (255, 200, 0), 'shape': 'banana'},
        'FRUIT002': {'name': 'Mangue', 'bg': (240, 230, 200), 'main_color': (255, 150, 0), 'shape': 'mango'},
        'FRUIT003': {'name': 'Orange', 'bg': (240, 240, 200), 'main_color': (255, 140, 0), 'shape': 'circle'},
        'FRUIT004': {'name': 'Papaye', 'bg': (245, 235, 220), 'main_color': (255, 100, 50), 'shape': 'oval'},
        # Légumes
        'VEG001': {'name': 'Tomate', 'bg': (245, 245, 240), 'main_color': (220, 20, 60), 'shape': 'circle'},
        'VEG002': {'name': 'Oignon', 'bg': (245, 245, 240), 'main_color': (200, 150, 80), 'shape': 'circle'},
        'VEG003': {'name': 'Ail', 'bg': (250, 250, 245), 'main_color': (240, 230, 200), 'shape': 'bulb'},
        'VEG004': {'name': 'Chou', 'bg': (240, 245, 240), 'main_color': (50, 150, 50), 'shape': 'circle'},
        # Produits laitiers
        'DAIRY001': {'name': 'Lait frais 1L', 'bg': (245, 245, 245), 'main_color': (200, 200, 220), 'shape': 'bottle'},
        'DAIRY002': {'name': 'Fromage blanc', 'bg': (248, 248, 248), 'main_color': (240, 240, 240), 'shape': 'box'},
        'DAIRY003': {'name': 'Yaourt nature 500ml', 'bg': (250, 248, 245), 'main_color': (255, 250, 200), 'shape': 'cup'},
        # Viandes et poissons
        'MEAT001': {'name': 'Poulet fermier 1kg', 'bg': (245, 240, 240), 'main_color': (210, 150, 100), 'shape': 'meat'},
        'MEAT002': {'name': 'Poisson frais', 'bg': (240, 245, 245), 'main_color': (180, 200, 220), 'shape': 'fish'},
        'MEAT003': {'name': 'Bœuf haché', 'bg': (245, 240, 240), 'main_color': (180, 100, 80), 'shape': 'meat'},
        # Boulangerie
        'BREAD001': {'name': 'Pain baguette', 'bg': (248, 245, 240), 'main_color': (210, 180, 140), 'shape': 'bread'},
        'BREAD002': {'name': 'Croissant', 'bg': (250, 248, 245), 'main_color': (220, 180, 120), 'shape': 'croissant'},
        'BREAD003': {'name': 'Gâteau au chocolat', 'bg': (245, 242, 240), 'main_color': (120, 80, 40), 'shape': 'cake'},
        # Boissons
        'DRINK001': {'name': 'Jus d\'orange 1L', 'bg': (245, 245, 240), 'main_color': (255, 160, 50), 'shape': 'bottle'},
        'DRINK002': {'name': 'Eau minérale 1.5L', 'bg': (245, 248, 250), 'main_color': (100, 200, 255), 'shape': 'bottle'},
        'DRINK003': {'name': 'Coca Cola 33cl', 'bg': (240, 240, 240), 'main_color': (180, 30, 30), 'shape': 'bottle'},
    }
    
    config = products_config.get(product_code, {
        'name': product_name, 
        'bg': (240, 240, 240), 
        'main_color': (150, 150, 150), 
        'shape': 'circle'
    })
    
    # Créer l'image avec un fond blanc
    img = Image.new('RGB', (400, 400), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Remplir avec la couleur de fond
    draw.rectangle([(0, 0), (400, 400)], fill=config['bg'])
    
    # Ajouter une ombre douce
    shadow_color = tuple(max(0, c - 30) for c in config['bg'])
    draw.ellipse([(50, 320), (350, 380)], fill=shadow_color)
    
    # Dessiner selon la forme
    shape = config.get('shape', 'circle')
    main_color = config['main_color']
    light_color = tuple(min(255, c + 40) for c in main_color)
    dark_color = tuple(max(0, c - 40) for c in main_color)
    
    if shape == 'circle':
        # Fruit rond (tomate, orange, etc.)
        draw.ellipse([(80, 80), (320, 320)], fill=main_color)
        draw.ellipse([(85, 85), (310, 310)], fill=light_color)
        draw.ellipse([(95, 95), (300, 300)], fill=main_color)
        # Brillance
        draw.ellipse([(110, 110), (170, 170)], fill=light_color)
    
    elif shape == 'banana':
        # Banane courbe
        points = [(80, 200), (120, 80), (180, 70), (240, 100), (280, 180), (250, 220), (180, 210), (120, 200)]
        draw.polygon(points, fill=main_color)
        # Détails
        draw.line([(120, 190), (260, 190)], fill=dark_color, width=2)
    
    elif shape == 'mango':
        # Mangue ovale
        draw.ellipse([(90, 100), (310, 300)], fill=main_color)
        draw.ellipse([(95, 105), (305, 295)], fill=light_color)
        # Feuille
        draw.polygon([(180, 60), (200, 40), (220, 60)], fill=(50, 150, 50))
    
    elif shape == 'oval':
        # Papaye ovale
        draw.ellipse([(100, 120), (300, 320)], fill=main_color)
        draw.ellipse([(105, 125), (295, 315)], fill=light_color)
    
    elif shape == 'bulb':
        # Ail bulbeux
        draw.ellipse([(120, 140), (280, 300)], fill=main_color)
        # Segments
        for i in range(6):
            angle = i * 60
            draw.line([(200, 150), (200 + 50 * i//3, 200)], fill=dark_color, width=1)
    
    elif shape == 'bottle':
        # Bouteille
        draw.rectangle([(120, 100), (280, 300)], fill=main_color)
        draw.rectangle([(150, 80), (250, 110)], fill=dark_color)  # Goulot
        draw.rectangle([(145, 75), (255, 85)], fill=dark_color)  # Bouchon
        # Brillance
        draw.rectangle([(125, 110), (145, 250)], fill=light_color)
    
    elif shape == 'bread':
        # Pain baguette
        draw.rectangle([(100, 150), (300, 250)], fill=main_color)
        # Entailles
        for x in range(120, 300, 30):
            draw.line([(x, 140), (x + 20, 160)], fill=dark_color, width=2)
            draw.line([(x, 260), (x + 20, 280)], fill=dark_color, width=2)
    
    elif shape == 'croissant':
        # Croissant
        draw.arc([(100, 100), (300, 300)], 0, 180, fill=main_color, width=60)
        # Points de croissant
        for i in range(3):
            draw.line([(150 + i*40, 200), (160 + i*40, 250)], fill=dark_color, width=2)
    
    elif shape == 'cake':
        # Gâteau
        draw.rectangle([(80, 180), (320, 300)], fill=main_color)
        draw.rectangle([(85, 175), (315, 185)], fill=light_color)  # Glaçage
        # Décoration
        draw.ellipse([(140, 160), (160, 180)], fill=(255, 100, 100))
        draw.ellipse([(220, 160), (240, 180)], fill=(255, 100, 100))
    
    elif shape == 'meat':
        # Viande
        draw.rectangle([(90, 120), (310, 280)], fill=main_color)
        # Texture
        for i in range(5):
            draw.line([(100, 140 + i*30), (300, 150 + i*30)], fill=dark_color, width=1)
    
    elif shape == 'fish':
        # Poisson
        body = [(100, 150), (250, 100), (300, 150), (250, 200), (100, 200)]
        draw.polygon(body, fill=main_color)
        # Œil
        draw.ellipse([(260, 130), (280, 150)], fill=(0, 0, 0))
        draw.ellipse([(268, 138), (272, 142)], fill=(255, 255, 255))
    
    elif shape == 'box':
        # Boîte (fromage)
        draw.rectangle([(100, 120), (300, 280)], fill=main_color)
        draw.rectangle([(105, 125), (295, 275)], fill=light_color)
    
    elif shape == 'cup':
        # Yaourt (tasse)
        draw.ellipse([(110, 140), (290, 200)], fill=main_color)
        draw.rectangle([(110, 200), (290, 300)], fill=main_color)
        draw.ellipse([(110, 290), (290, 310)], fill=dark_color)
        # Brillance
        draw.rectangle([(125, 210), (145, 280)], fill=light_color)
    
    # Ajouter le nom du produit
    draw.text((200, 350), product_name[:20], fill=(80, 80, 80), anchor='mm')
    
    # Sauvegarder dans un BytesIO
    img_io = io.BytesIO()
    img.save(img_io, format='PNG')
    img_io.seek(0)
    return img_io

class Command(BaseCommand):
    help = 'Remplit la base de données avec des données d\'exemple'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Création des catégories...'))
        
        # Créer les catégories
        categories_data = [
            {'name': 'Fruits frais', 'description': 'Fruits frais locaux et importés'},
            {'name': 'Légumes', 'description': 'Légumes de saison'},
            {'name': 'Produits laitiers', 'description': 'Lait, fromage, yaourt'},
            {'name': 'Viandes et poissons', 'description': 'Viande fraîche et poissons'},
            {'name': 'Boulangerie', 'description': 'Pain et pâtisseries'},
            {'name': 'Boissons', 'description': 'Jus, eau, sodas'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description'], 'is_active': True}
            )
            categories[cat.name] = cat
            if created:
                self.stdout.write(f"  ✓ Catégorie '{cat.name}' créée")
        
        self.stdout.write(self.style.SUCCESS('\nCréation des produits...'))
        
        # Créer les produits
        products_data = [
            # Fruits
            {
                'code': 'FRUIT001',
                'name': 'Banane',
                'category': 'Fruits frais',
                'purchase_price': 50,
                'selling_price': 100,
                'discount_price': 80,
                'quantity': 200,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=10),
                'color': (255, 200, 0)  # Jaune
            },
            {
                'code': 'FRUIT002',
                'name': 'Mangue',
                'category': 'Fruits frais',
                'purchase_price': 100,
                'selling_price': 200,
                'discount_price': 150,
                'quantity': 150,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=7),
                'color': (255, 165, 0)  # Orange
            },
            {
                'code': 'FRUIT003',
                'name': 'Orange',
                'category': 'Fruits frais',
                'purchase_price': 75,
                'selling_price': 150,
                'quantity': 180,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=14),
                'color': (255, 140, 0)  # Orange foncé
            },
            {
                'code': 'FRUIT004',
                'name': 'Papaye',
                'category': 'Fruits frais',
                'purchase_price': 80,
                'selling_price': 180,
                'quantity': 5,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=5),
                'color': (255, 127, 80)  # Couleur papaye
            },
            
            # Légumes
            {
                'code': 'VEG001',
                'name': 'Tomate',
                'category': 'Légumes',
                'purchase_price': 40,
                'selling_price': 100,
                'quantity': 300,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=3),
                'color': (220, 20, 60)  # Rouge tomate
            },
            {
                'code': 'VEG002',
                'name': 'Oignon',
                'category': 'Légumes',
                'purchase_price': 30,
                'selling_price': 80,
                'quantity': 250,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=21),
                'color': (160, 82, 45)  # Marron
            },
            {
                'code': 'VEG003',
                'name': 'Ail',
                'category': 'Légumes',
                'purchase_price': 200,
                'selling_price': 500,
                'quantity': 8,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=30),
                'color': (240, 230, 200)  # Beige
            },
            {
                'code': 'VEG004',
                'name': 'Chou',
                'category': 'Légumes',
                'purchase_price': 25,
                'selling_price': 60,
                'quantity': 120,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=7),
                'color': (34, 139, 34)  # Vert foncé
            },
            
            # Produits laitiers
            {
                'code': 'DAIRY001',
                'name': 'Lait frais 1L',
                'category': 'Produits laitiers',
                'purchase_price': 400,
                'selling_price': 600,
                'quantity': 100,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(days=2),
                'color': (245, 245, 220)  # Blanc lait
            },
            {
                'code': 'DAIRY002',
                'name': 'Fromage blanc',
                'category': 'Produits laitiers',
                'purchase_price': 800,
                'selling_price': 1200,
                'quantity': 50,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(days=5),
                'color': (240, 240, 240)  # Blanc cassé
            },
            {
                'code': 'DAIRY003',
                'name': 'Yaourt nature 500ml',
                'category': 'Produits laitiers',
                'purchase_price': 300,
                'selling_price': 500,
                'quantity': 200,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(days=7),
                'color': (255, 255, 200)  # Jaune pâle
            },
            
            # Viandes et poissons
            {
                'code': 'MEAT001',
                'name': 'Poulet fermier 1kg',
                'category': 'Viandes et poissons',
                'purchase_price': 1500,
                'selling_price': 2500,
                'quantity': 30,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(days=1),
                'color': (210, 105, 30)  # Marron rôti
            },
            {
                'code': 'MEAT002',
                'name': 'Poisson frais (capitaine)',
                'category': 'Viandes et poissons',
                'purchase_price': 2000,
                'selling_price': 3500,
                'quantity': 20,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=1),
                'color': (192, 192, 192)  # Gris argent
            },
            {
                'code': 'MEAT003',
                'name': 'Bœuf haché',
                'category': 'Viandes et poissons',
                'purchase_price': 1800,
                'selling_price': 3000,
                'quantity': 25,
                'unit': 'kg',
                'expiry_date': timezone.now().date() + timedelta(days=2),
                'color': (139, 69, 19)  # Marron boeuf
            },
            
            # Boulangerie
            {
                'code': 'BREAD001',
                'name': 'Pain baguette',
                'category': 'Boulangerie',
                'purchase_price': 150,
                'selling_price': 300,
                'quantity': 50,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(days=1),
                'color': (210, 180, 140)  # Tan pain
            },
            {
                'code': 'BREAD002',
                'name': 'Croissant',
                'category': 'Boulangerie',
                'purchase_price': 80,
                'selling_price': 200,
                'quantity': 100,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(hours=6),
                'color': (222, 184, 135)  # Bisque
            },
            {
                'code': 'BREAD003',
                'name': 'Gâteau au chocolat',
                'category': 'Boulangerie',
                'purchase_price': 300,
                'selling_price': 600,
                'quantity': 15,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(days=2),
                'color': (101, 67, 33)  # Marron chocolat
            },
            
            # Boissons
            {
                'code': 'DRINK001',
                'name': 'Jus d\'orange 1L',
                'category': 'Boissons',
                'purchase_price': 500,
                'selling_price': 800,
                'quantity': 80,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(days=30),
                'color': (255, 165, 0)  # Orange jus
            },
            {
                'code': 'DRINK002',
                'name': 'Eau minérale 1.5L',
                'category': 'Boissons',
                'purchase_price': 300,
                'selling_price': 500,
                'quantity': 200,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(days=365),
                'color': (173, 216, 230)  # Bleu eau
            },
            {
                'code': 'DRINK003',
                'name': 'Coca Cola 33cl',
                'category': 'Boissons',
                'purchase_price': 400,
                'selling_price': 700,
                'quantity': 150,
                'unit': 'piece',
                'expiry_date': timezone.now().date() + timedelta(days=180),
                'color': (139, 0, 0)  # Marron foncé coca
            },
        ]
        
        products = {}
        for prod_data in products_data:
            category = categories[prod_data.pop('category')]
            color = prod_data.pop('color', (100, 100, 100))
            product_name = prod_data['name']
            product_code = prod_data['code']
            
            # Créer l'image
            img_io = create_product_image(product_name, product_code)
            image_filename = f"{product_code}.png"
            
            prod, created = Product.objects.get_or_create(
                code=prod_data['code'],
                defaults={
                    **prod_data,
                    'category': category,
                    'purchase_price': Decimal(str(prod_data['purchase_price'])),
                    'selling_price': Decimal(str(prod_data['selling_price'])),
                    'discount_price': Decimal(str(prod_data.get('discount_price', prod_data['selling_price']))),
                    'is_active': True,
                    'min_stock_level': 10
                }
            )
            
            # Ajouter l'image si le produit vient d'être créé ou s'il n'a pas d'image
            if created or not prod.image:
                prod.image.save(image_filename, ContentFile(img_io.read()), save=True)
                
            products[prod.code] = prod
            if created:
                self.stdout.write(f"  ✓ Produit '{prod.name}' créé avec image")
        
        self.stdout.write(self.style.SUCCESS('\nCréation des clients...'))
        
        # Créer les clients
        customers_data = [
            {
                'first_name': 'Client',
                'last_name': 'Démo 1',
                'phone': '0000000001',
                'email': 'client1@example.com',
                'gender': 'M',
                'address': 'Adresse fictive 1',
                'city': 'Ville fictive',
                'postal_code': '00000'
            },
            {
                'first_name': 'Client',
                'last_name': 'Démo 2',
                'phone': '0000000002',
                'email': 'client2@example.com',
                'gender': 'F',
                'address': 'Adresse fictive 2',
                'city': 'Ville fictive',
                'postal_code': '00000'
            },
            {
                'first_name': 'Client',
                'last_name': 'Démo 3',
                'phone': '0000000003',
                'email': 'client3@example.com',
                'gender': 'M',
                'address': 'Adresse fictive 3',
                'city': 'Ville fictive',
                'postal_code': '00000'
            },
            {
                'first_name': 'Client',
                'last_name': 'Démo 4',
                'phone': '0000000004',
                'email': 'client4@example.com',
                'gender': 'F',
                'address': 'Adresse fictive 4',
                'city': 'Ville fictive',
                'postal_code': '00000'
            },
            {
                'first_name': 'Client',
                'last_name': 'Démo 5',
                'phone': '0000000005',
                'email': 'client5@example.com',
                'gender': 'M',
                'address': 'Adresse fictive 5',
                'city': 'Ville fictive',
                'postal_code': '00000'
            },
        ]
        
        customers = {}
        for cust_data in customers_data:
            cust, created = Customer.objects.get_or_create(
                phone=cust_data['phone'],
                defaults={**cust_data, 'is_active': True}
            )
            customers[cust.phone] = cust
            if created:
                self.stdout.write(f"  ✓ Client '{cust.full_name}' créé")
        
        self.stdout.write(self.style.SUCCESS('\nCréation des commandes et paiements...'))
        
        # Créer les commandes
        from foodstore.store.signals import generate_order_number
        
        orders_created = 0
        for i in range(15):
            customer = random.choice(list(customers.values()))
            
            # Nombre d'articles aléatoire
            num_items = random.randint(1, 4)
            selected_products = random.sample(list(products.values()), num_items)
            
            subtotal = Decimal('0')
            order_items = []
            
            for product in selected_products:
                quantity = random.randint(1, 5)
                unit_price = product.selling_price
                item_subtotal = quantity * unit_price
                subtotal += item_subtotal
                order_items.append({
                    'product': product,
                    'quantity': quantity,
                    'unit_price': unit_price,
                    'discount': Decimal('0')
                })
            
            discount_amount = Decimal('0')
            if random.random() > 0.7:
                discount_amount = subtotal * Decimal('0.1')
            
            tax_amount = (subtotal - discount_amount) * Decimal('0.18')
            total = subtotal - discount_amount + tax_amount
            
            order_number = generate_order_number()
            
            # Créer la commande
            order = Order.objects.create(
                order_number=order_number,
                customer=customer,
                subtotal=subtotal,
                discount_amount=discount_amount,
                tax_amount=tax_amount,
                total=total,
                status=random.choice(['pending', 'confirmed', 'completed']),
                payment_status='unpaid',
                created_at=timezone.now() - timedelta(days=random.randint(0, 30))
            )
            
            # Créer les articles
            for item_data in order_items:
                OrderItem.objects.create(
                    order=order,
                    product=item_data['product'],
                    quantity=item_data['quantity'],
                    unit_price=item_data['unit_price'],
                    discount=item_data['discount']
                )
            
            # Créer un paiement si la commande est complétée
            if order.status == 'completed':
                paid_amount = total if random.random() > 0.3 else total * Decimal('0.5')
                payment = Payment.objects.create(
                    order=order,
                    amount=paid_amount,
                    method=random.choice(['cash', 'card', 'mobile_money']),
                    status='completed',
                    reference=f'TXN-{order.order_number}'
                )
                order.amount_paid = paid_amount
                if paid_amount >= total:
                    order.payment_status = 'paid'
                else:
                    order.payment_status = 'partial'
                order.save(update_fields=['amount_paid', 'payment_status'])
            
            orders_created += 1
            if orders_created % 5 == 0:
                self.stdout.write(f"  ✓ {orders_created} commandes créées...")
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Base de données remplie avec succès!'))
        self.stdout.write(self.style.WARNING(f'\n📊 Résumé:'))
        self.stdout.write(f'  • {Category.objects.count()} catégories')
        self.stdout.write(f'  • {Product.objects.count()} produits')
        self.stdout.write(f'  • {Customer.objects.count()} clients')
        self.stdout.write(f'  • {Order.objects.count()} commandes')
        self.stdout.write(f'  • {Payment.objects.count()} paiements')
