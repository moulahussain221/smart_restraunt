# Smart Restaurant Management System

A full-featured Django-based restaurant management system with ordering, reservations, and admin dashboard.

## Features

- **User Authentication**: Login, Register, Logout
- **Menu Management**: Browse menu by categories, search, filter
- **Shopping Cart**: Add items, update quantities, remove items
- **Order System**: Place orders, track status (Pending → Preparing → Ready → Completed)
- **Table Reservations**: Book tables with date/time selection
- **Feedback System**: Rate food and leave comments
- **Admin Dashboard**: View statistics, manage orders, menu, tables

## Tech Stack

- **Backend**: Django 5.0+
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript

## Installation

1. Navigate to the project directory:
```bash
cd smart_restaurant
```

2. Create virtual environment (optional):
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install django
```

4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create superuser (admin):
```bash
python create_superuser.py
```

6. Populate sample data (optional):
```bash
python manage.py populate_data
```

7. Run the server:
```bash
python manage.py runserver
```

## Login Credentials

- **Admin Panel**: http://127.0.0.1:8000/admin/
  - Username: `admin`
  - Password: `admin123`

- **Regular User**: Register at http://127.0.0.1:8000/register/

## URL Routes

| Route | Description |
|-------|-------------|
| `/` | Home page |
| `/login/` | Login page |
| `/register/` | Registration page |
| `/logout/` | Logout |
| `/dashboard/` | User dashboard |
| `/menu/` | Menu listing |
| `/menu/<id>/` | Menu item detail |
| `/cart/` | Shopping cart |
| `/checkout/` | Checkout page |
| `/orders/` | User orders |
| `/order/<id>/` | Order detail |
| `/reservation/` | Table reservation |
| `/feedback/` | Submit feedback |
| `/admin-dashboard/` | Admin dashboard |
| `/admin/` | Django admin panel |

## Project Structure

```
smart_restaurant/
├── manage.py
├── db.sqlite3
├── create_superuser.py
├── .gitignore
├── README.md
├── smart_restaurant/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── restaurant/
│   ├── __init__.py
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── admin.py
│   ├── apps.py
│   ├── context_processors.py
│   ├── migrations/
│   └── management/commands/
│       └── populate_data.py
├── templates/
│   └── restaurant/
│       ├── base.html
│       ├── home.html
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       ├── menu.html
│       ├── menu_detail.html
│       ├── cart.html
│       ├── checkout.html
│       ├── orders.html
│       ├── order_detail.html
│       ├── reservation.html
│       ├── feedback.html
│       └── admin_dashboard.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## Sample Data

The project includes sample data:
- 5 Categories (Appetizers, Main Course, Desserts, Beverages, Salads)
- 28 Menu Items
- 9 Tables

## License

MIT License
