from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from restaurant.models import Category, MenuItem, Table


class Command(BaseCommand):
    help = 'Populates the database with sample data'

    def handle(self, *args, **kwargs):
        # Create categories
        categories_data = [
            {'name': 'Appetizers', 'description': 'Start your meal with our delicious appetizers'},
            {'name': 'Main Course', 'description': 'Hearty main dishes to satisfy your hunger'},
            {'name': 'Desserts', 'description': 'Sweet treats to end your meal'},
            {'name': 'Beverages', 'description': 'Refreshing drinks'},
            {'name': 'Salads', 'description': 'Fresh and healthy salads'},
        ]
        
        categories = []
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories.append(cat)
            if created:
                self.stdout.write(f'Created category: {cat.name}')
        
        # Create menu items
        menu_items_data = [
            # Appetizers
            {'name': 'Bruschetta', 'description': 'Toasted bread topped with fresh tomatoes, garlic, and basil', 'price': 8.99, 'category': categories[0], 'is_best_seller': True},
            {'name': 'Garlic Bread', 'description': 'Crispy bread with garlic butter and herbs', 'price': 5.99, 'category': categories[0]},
            {'name': 'Chicken Wings', 'description': 'Crispy fried wings with your choice of sauce', 'price': 10.99, 'category': categories[0], 'is_best_seller': True},
            {'name': 'Spring Rolls', 'description': 'Crispy vegetable spring rolls with dipping sauce', 'price': 7.99, 'category': categories[0]},
            {'name': 'Soup of the Day', 'description': 'Ask your server about today\'s fresh soup', 'price': 4.99, 'category': categories[0]},
            
            # Main Course
            {'name': 'Grilled Salmon', 'description': 'Fresh Atlantic salmon with lemon butter sauce', 'price': 24.99, 'category': categories[1], 'is_best_seller': True},
            {'name': 'Ribeye Steak', 'description': '12oz ribeye with mashed potatoes and vegetables', 'price': 32.99, 'category': categories[1], 'is_best_seller': True},
            {'name': 'Chicken Parmesan', 'description': 'Breaded chicken with marinara and melted cheese', 'price': 18.99, 'category': categories[1]},
            {'name': 'Pasta Carbonara', 'description': 'Classic Italian pasta with eggs, cheese, and pancetta', 'price': 16.99, 'category': categories[1]},
            {'name': 'Vegetable Stir Fry', 'description': 'Fresh seasonal vegetables in savory sauce', 'price': 14.99, 'category': categories[1]},
            {'name': 'Fish and Chips', 'description': 'Beer-battered cod with crispy fries', 'price': 15.99, 'category': categories[1]},
            {'name': 'Lamb Chops', 'description': 'Grilled lamb chops with mint sauce', 'price': 28.99, 'category': categories[1]},
            
            # Desserts
            {'name': 'Chocolate Lava Cake', 'description': 'Warm chocolate cake with molten center', 'price': 8.99, 'category': categories[2], 'is_best_seller': True},
            {'name': 'Tiramisu', 'description': 'Classic Italian coffee-flavored dessert', 'price': 7.99, 'category': categories[2]},
            {'name': 'Cheesecake', 'description': 'Creamy New York style cheesecake', 'price': 6.99, 'category': categories[2]},
            {'name': 'Apple Pie', 'description': 'Warm apple pie with cinnamon', 'price': 5.99, 'category': categories[2]},
            {'name': 'Ice Cream Sundae', 'description': 'Three scoops with toppings', 'price': 6.99, 'category': categories[2]},
            
            # Beverages
            {'name': 'Fresh Lemonade', 'description': 'Homemade lemonade', 'price': 3.99, 'category': categories[3]},
            {'name': 'Coffee', 'description': 'Freshly brewed coffee', 'price': 2.99, 'category': categories[3]},
            {'name': 'Soft Drinks', 'description': 'Coke, Sprite, or Fanta', 'price': 2.49, 'category': categories[3]},
            {'name': 'Mango Smoothie', 'description': 'Fresh mango blended with yogurt', 'price': 5.99, 'category': categories[3]},
            {'name': 'Iced Tea', 'description': 'Freshly brewed iced tea', 'price': 2.99, 'category': categories[3]},
            
            # Salads
            {'name': 'Caesar Salad', 'description': 'Romaine lettuce with Caesar dressing', 'price': 9.99, 'category': categories[4], 'is_best_seller': True},
            {'name': 'Greek Salad', 'description': 'Fresh vegetables with feta cheese', 'price': 10.99, 'category': categories[4]},
            {'name': 'Garden Salad', 'description': 'Mixed greens with house dressing', 'price': 7.99, 'category': categories[4]},
            {'name': 'Cobb Salad', 'description': 'Chicken, bacon, egg, and avocado', 'price': 12.99, 'category': categories[4]},
        ]
        
        for item_data in menu_items_data:
            category = item_data.pop('category')
            is_best_seller = item_data.pop('is_best_seller', False)
            item, created = MenuItem.objects.get_or_create(
                name=item_data['name'],
                defaults={
                    'description': item_data['description'],
                    'price': item_data['price'],
                    'category': category,
                    'available': True,
                    'is_best_seller': is_best_seller,
                }
            )
            if created:
                self.stdout.write(f'Created menu item: {item.name}')
        
        # Create tables
        tables_data = [
            {'table_number': '1', 'capacity': 2, 'status': 'Available'},
            {'table_number': '2', 'capacity': 2, 'status': 'Available'},
            {'table_number': '3', 'capacity': 4, 'status': 'Available'},
            {'table_number': '4', 'capacity': 4, 'status': 'Available'},
            {'table_number': '5', 'capacity': 4, 'status': 'Available'},
            {'table_number': '6', 'capacity': 6, 'status': 'Available'},
            {'table_number': '7', 'capacity': 6, 'status': 'Available'},
            {'table_number': '8', 'capacity': 8, 'status': 'Available'},
            {'table_number': 'VIP', 'capacity': 10, 'status': 'Available'},
        ]
        
        for table_data in tables_data:
            table, created = Table.objects.get_or_create(
                table_number=table_data['table_number'],
                defaults={
                    'capacity': table_data['capacity'],
                    'status': table_data['status'],
                }
            )
            if created:
                self.stdout.write(f'Created table: {table.table_number}')
        
        self.stdout.write(self.style.SUCCESS('Successfully populated database with sample data!'))

