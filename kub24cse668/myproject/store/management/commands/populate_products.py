from django.core.management.base import BaseCommand
from store.models import Product


class Command(BaseCommand):
    help = 'Populates the database with sample products'

    def handle(self, *args, **options):
        # Clear existing products
        Product.objects.all().delete()
        
        products = [
            # Electronics
            {'name': 'Laptop Pro 15', 'description': 'High-performance laptop with 16GB RAM, 512GB SSD, and Intel Core i7 processor. Perfect for professionals and gamers.', 'price': 1299.99, 'stock': 25, 'category': 'Electronics'},
            {'name': 'Wireless Mouse', 'description': 'Ergonomic wireless mouse with precision tracking and long battery life.', 'price': 29.99, 'stock': 100, 'category': 'Electronics'},
            {'name': 'Bluetooth Headphones', 'description': 'Premium noise-canceling headphones with 30-hour battery life.', 'price': 199.99, 'stock': 50, 'category': 'Electronics'},
            {'name': 'Smartphone X12', 'description': 'Latest flagship phone with 6.7-inch display, 128GB storage, and 108MP camera.', 'price': 899.99, 'stock': 30, 'category': 'Electronics'},
            {'name': 'Tablet Air', 'description': '10.9-inch tablet with M1 chip, perfect for work and entertainment.', 'price': 599.99, 'stock': 20, 'category': 'Electronics'},
            {'name': 'Smart Watch', 'description': 'Fitness tracker with heart rate monitor, GPS, and 7-day battery.', 'price': 249.99, 'stock': 45, 'category': 'Electronics'},
            {'name': 'Gaming Console', 'description': 'Next-gen gaming console with 4K graphics and 1TB storage.', 'price': 499.99, 'stock': 15, 'category': 'Electronics'},
            {'name': 'Wireless Keyboard', 'description': 'Mechanical keyboard with RGB lighting and programmable keys.', 'price': 89.99, 'stock': 60, 'category': 'Electronics'},
            
            # Clothing
            {'name': 'Denim Jacket', 'description': 'Classic denim jacket with modern fit. Perfect for casual outings.', 'price': 79.99, 'stock': 40, 'category': 'Clothing'},
            {'name': 'Cotton T-Shirt', 'description': 'Premium cotton t-shirt available in multiple colors.', 'price': 19.99, 'stock': 200, 'category': 'Clothing'},
            {'name': 'Running Shoes', 'description': 'Lightweight running shoes with superior cushioning.', 'price': 119.99, 'stock': 35, 'category': 'Clothing'},
            {'name': 'Winter Parka', 'description': 'Warm winter parka with water-resistant exterior.', 'price': 199.99, 'stock': 25, 'category': 'Clothing'},
            {'name': 'Leather Belt', 'description': 'Genuine leather belt with classic buckle.', 'price': 39.99, 'stock': 80, 'category': 'Clothing'},
            {'name': 'Sports Cap', 'description': 'Adjustable sports cap with moisture-wicking fabric.', 'price': 24.99, 'stock': 120, 'category': 'Clothing'},
            {'name': 'Wool Sweater', 'description': 'Cozy wool sweater for cold weather.', 'price': 89.99, 'stock': 50, 'category': 'Clothing'},
            {'name': 'Casual Pants', 'description': 'Comfortable casual pants with flexible fit.', 'price': 49.99, 'stock': 70, 'category': 'Clothing'},
            
            # Home & Garden
            {'name': 'LED Desk Lamp', 'description': 'Adjustable LED lamp with multiple brightness levels.', 'price': 45.99, 'stock': 90, 'category': 'Home & Garden'},
            {'name': 'Plant Pot Set', 'description': 'Set of 3 ceramic plant pots in modern design.', 'price': 34.99, 'stock': 55, 'category': 'Home & Garden'},
            {'name': 'Throw Pillows', 'description': 'Set of 2 decorative throw pillows.', 'price': 29.99, 'stock': 75, 'category': 'Home & Garden'},
            {'name': 'Wall Clock', 'description': 'Modern minimalist wall clock with silent movement.', 'price': 39.99, 'stock': 40, 'category': 'Home & Garden'},
            {'name': 'Bed Sheets', 'description': 'Queen-size bed sheets, 400 thread count cotton.', 'price': 69.99, 'stock': 30, 'category': 'Home & Garden'},
            {'name': 'Vacuum Cleaner', 'description': 'Cordless vacuum cleaner with powerful suction.', 'price': 149.99, 'stock': 20, 'category': 'Home & Garden'},
            {'name': 'Air Purifier', 'description': 'HEPA air purifier for clean home air.', 'price': 129.99, 'stock': 25, 'category': 'Home & Garden'},
            {'name': 'Coffee Maker', 'description': 'Programmable coffee maker with thermal carafe.', 'price': 79.99, 'stock': 35, 'category': 'Home & Garden'},
            
            # Books
            {'name': 'Python Programming', 'description': 'Comprehensive guide to Python programming for beginners.', 'price': 49.99, 'stock': 100, 'category': 'Books'},
            {'name': 'Data Science Handbook', 'description': 'Essential reference for data scientists.', 'price': 59.99, 'stock': 60, 'category': 'Books'},
            {'name': 'Web Development Guide', 'description': 'Full-stack web development tutorial.', 'price': 44.99, 'stock': 75, 'category': 'Books'},
            {'name': 'Machine Learning Basics', 'description': 'Introduction to machine learning concepts.', 'price': 54.99, 'stock': 50, 'category': 'Books'},
            {'name': 'JavaScript Essentials', 'description': 'Master JavaScript programming.', 'price': 39.99, 'stock': 85, 'category': 'Books'},
            {'name': 'Database Design', 'description': 'Best practices for database design.', 'price': 47.99, 'stock': 45, 'category': 'Books'},
            {'name': 'Cloud Computing', 'description': 'Guide to cloud services and deployment.', 'price': 52.99, 'stock': 40, 'category': 'Books'},
            {'name': 'Cyber Security', 'description': 'Protect your systems with these essential tips.', 'price': 49.99, 'stock': 55, 'category': 'Books'},
            
            # Sports
            {'name': 'Yoga Mat', 'description': 'Non-slip yoga mat with carrying strap.', 'price': 24.99, 'stock': 150, 'category': 'Sports'},
            {'name': 'Dumbbells Set', 'description': 'Set of 2 adjustable dumbbells.', 'price': 89.99, 'stock': 30, 'category': 'Sports'},
            {'name': 'Tennis Racket', 'description': 'Professional-grade tennis racket.', 'price': 129.99, 'stock': 25, 'category': 'Sports'},
            {'name': 'Soccer Ball', 'description': 'Official size soccer ball with pump.', 'price': 29.99, 'stock': 80, 'category': 'Sports'},
            {'name': 'Basketball', 'description': 'Indoor/outdoor basketball with superior grip.', 'price': 34.99, 'stock': 60, 'category': 'Sports'},
            {'name': 'Cycling Helmet', 'description': 'Safety-certified cycling helmet.', 'price': 49.99, 'stock': 45, 'category': 'Sports'},
            {'name': 'Resistance Bands', 'description': 'Set of 5 resistance bands for workout.', 'price': 19.99, 'stock': 120, 'category': 'Sports'},
            {'name': 'Water Bottle', 'description': 'Insulated water bottle, 32oz capacity.', 'price': 14.99, 'stock': 200, 'category': 'Sports'},
        ]
        
        for product_data in products:
            Product.objects.create(**product_data)
        
        self.stdout.write(self.style.SUCCESS(f'Successfully created {len(products)} products!'))

