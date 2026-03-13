from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.db.models import Sum, Count, Avg
from django.utils import timezone
from datetime import datetime, timedelta
import qrcode
from io import BytesIO
from django.core.mail import send_mail

from .models import Category, MenuItem, Table, Order, OrderItem, Reservation, Feedback, Notification
from .forms import UserRegistrationForm, ReservationForm, FeedbackForm


def home(request):
    """Home page view with AI recommendations"""
    categories = Category.objects.all()
    best_sellers = MenuItem.objects.filter(available=True, is_best_seller=True)[:6]
    featured_items = MenuItem.objects.filter(available=True)[:8]
    
    # AI Recommendations based on popular items and user history
    recommendations = get_recommendations(request.user) if request.user.is_authenticated else []
    
    context = {
        'categories': categories,
        'best_sellers': best_sellers,
        'featured_items': featured_items,
        'recommendations': recommendations,
    }
    return render(request, 'restaurant/home.html', context)


def get_recommendations(user):
    """Simple AI recommendation system"""
    recommendations = []
    
    # Get popular items (best sellers and highly rated)
    popular_items = MenuItem.objects.filter(
        available=True, 
        is_best_seller=True
    )[:4]
    
    if popular_items:
        recommendations.extend(popular_items)
    
    # If user is authenticated, also recommend based on their order history
    if user.is_authenticated:
        user_orders = Order.objects.filter(user=user)
        if user_orders.exists():
            # Get most ordered items
            from django.db.models import Count
            ordered_items = OrderItem.objects.filter(
                order__user=user
            ).values('menu_item').annotate(
                total_ordered=Count('menu_item')
            ).order_by('-total_ordered')[:2]
            
            for item in ordered_items:
                menu_item = MenuItem.objects.filter(id=item['menu_item'], available=True).first()
                if menu_item and menu_item not in recommendations:
                    recommendations.append(menu_item)
    
    return recommendations[:6]


def register(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Smart Restaurant.')
            return redirect('dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{error}")
    else:
        form = UserRegistrationForm()
    
    return render(request, 'restaurant/register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'restaurant/login.html')


def logout_view(request):
    """User logout view"""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required
def dashboard(request):
    """User dashboard view"""
    # Check if user is admin
    if request.user.is_staff:
        return redirect('admin_dashboard')
    
    recent_orders = Order.objects.filter(user=request.user)[:5]
    reservations = Reservation.objects.filter(user=request.user)[:5]
    
    # Calculate statistics
    total_orders = Order.objects.filter(user=request.user).count()
    total_spent = Order.objects.filter(user=request.user).aggregate(Sum('total_price'))['total_price__sum'] or 0
    
    context = {
        'recent_orders': recent_orders,
        'reservations': reservations,
        'total_orders': total_orders,
        'total_spent': total_spent,
    }
    return render(request, 'restaurant/dashboard.html', context)


@login_required
def admin_dashboard(request):
    """Admin dashboard view"""
    if not request.user.is_staff:
        return redirect('dashboard')
    
    # Statistics
    total_orders = Order.objects.count()
    total_menu_items = MenuItem.objects.count()
    total_reservations = Reservation.objects.count()
    total_revenue = Order.objects.aggregate(Sum('total_price'))['total_price__sum'] or 0
    
    # Recent orders
    recent_orders = Order.objects.all()[:10]
    
    # Today's orders
    today = timezone.now().date()
    today_orders = Order.objects.filter(created_at__date=today)
    today_revenue = today_orders.aggregate(Sum('total_price'))['total_price__sum'] or 0
    
    # Pending orders
    pending_orders = Order.objects.filter(status='Pending').count()
    
    # Feedback statistics
    avg_rating = Feedback.objects.aggregate(Avg('rating'))['rating__avg'] or 0
    
    # Orders by status
    orders_by_status = Order.objects.values('status').annotate(count=Count('id'))
    
    # Recent feedback
    recent_feedback = Feedback.objects.all()[:5]
    
    context = {
        'total_orders': total_orders,
        'total_menu_items': total_menu_items,
        'total_reservations': total_reservations,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders,
        'today_orders': today_orders.count(),
        'today_revenue': today_revenue,
        'pending_orders': pending_orders,
        'avg_rating': round(avg_rating, 1),
        'orders_by_status': orders_by_status,
        'recent_feedback': recent_feedback,
    }
    return render(request, 'restaurant/admin_dashboard.html', context)


def menu(request):
    """Menu list view with filtering"""
    categories = Category.objects.all()
    category_id = request.GET.get('category')
    search_query = request.GET.get('search')
    
    menu_items = MenuItem.objects.filter(available=True)
    
    if category_id:
        menu_items = menu_items.filter(category_id=category_id)
    
    if search_query:
        menu_items = menu_items.filter(name__icontains=search_query)
    
    context = {
        'menu_items': menu_items,
        'categories': categories,
        'selected_category': category_id,
        'search_query': search_query,
    }
    return render(request, 'restaurant/menu.html', context)


def menu_detail(request, id):
    """Menu item detail view"""
    menu_item = get_object_or_404(MenuItem, id=id)
    related_items = MenuItem.objects.filter(category=menu_item.category).exclude(id=id)[:4]
    
    return render(request, 'restaurant/menu_detail.html', {
        'menu_item': menu_item,
        'related_items': related_items,
    })


def search_menu(request):
    """Search menu items"""
    query = request.GET.get('q', '')
    menu_items = []
    
    if query:
        menu_items = MenuItem.objects.filter(
            name__icontains=query,
            available=True
        )[:10]
    
    return JsonResponse({
        'menu_items': [
            {
                'id': item.id,
                'name': item.name,
                'price': str(item.price),
                'category': item.category.name,
            }
            for item in menu_items
        ]
    })


@login_required
def add_to_cart(request):
    """Add item to cart"""
    if request.method == 'POST':
        menu_item_id = request.POST.get('menu_item_id')
        quantity = int(request.POST.get('quantity', 1))
        
        menu_item = get_object_or_404(MenuItem, id=menu_item_id, available=True)
        
        cart = request.session.get('cart', {})
        
        if str(menu_item_id) in cart:
            cart[str(menu_item_id)] += quantity
        else:
            cart[str(menu_item_id)] = quantity
        
        request.session['cart'] = cart
        messages.success(request, f'{menu_item.name} added to cart!')
        
        return redirect('cart')
    
    return redirect('menu')


@login_required
def update_cart(request):
    """Update cart item quantity"""
    if request.method == 'POST':
        menu_item_id = request.POST.get('menu_item_id')
        quantity = int(request.POST.get('quantity', 1))
        
        cart = request.session.get('cart', {})
        
        if str(menu_item_id) in cart:
            if quantity > 0:
                cart[str(menu_item_id)] = quantity
            else:
                del cart[str(menu_item_id)]
        
        request.session['cart'] = cart
    
    return redirect('cart')


@login_required
def remove_from_cart(request, menu_item_id):
    """Remove item from cart"""
    cart = request.session.get('cart', {})
    
    if str(menu_item_id) in cart:
        del cart[str(menu_item_id)]
        request.session['cart'] = cart
        messages.success(request, 'Item removed from cart.')
    
    return redirect('cart')


@login_required
def cart(request):
    """View cart"""
    return render(request, 'restaurant/cart.html')


@login_required
def checkout(request):
    """Checkout view"""
    cart = request.session.get('cart', {})
    
    if not cart:
        messages.warning(request, 'Your cart is empty.')
        return redirect('menu')
    
    # Calculate total
    menu_items = MenuItem.objects.filter(id__in=cart.keys())
    total = sum(item.price * cart[str(item.id)] for item in menu_items)
    
    # Get available tables
    available_tables = Table.objects.filter(status='Available')
    
    if request.method == 'POST':
        table_id = request.POST.get('table')
        notes = request.POST.get('notes', '')
        
        table = Table.objects.get(id=table_id) if table_id else None
        
        # Create order
        order = Order.objects.create(
            user=request.user,
            table=table,
            total_price=total,
            notes=notes,
        )
        
        # Create order items
        for item in menu_items:
            quantity = cart[str(item.id)]
            OrderItem.objects.create(
                order=order,
                menu_item=item,
                quantity=quantity,
                price=item.price,
            )
        
        # Clear cart
        request.session['cart'] = {}
        
        # Update table status if selected
        if table:
            table.status = 'Reserved'
            table.save()
        
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('order_detail', id=order.id)
    
    context = {
        'cart_items': [
            {
                'menu_item': item,
                'quantity': cart[str(item.id)],
                'total': item.price * cart[str(item.id)],
            }
            for item in menu_items
        ],
        'total': total,
        'available_tables': available_tables,
    }
    return render(request, 'restaurant/checkout.html', context)


@login_required
def orders(request):
    """User orders view"""
    orders = Order.objects.filter(user=request.user)
    status_filter = request.GET.get('status')
    
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    return render(request, 'restaurant/orders.html', {
        'orders': orders,
        'status_filter': status_filter,
    })


@login_required
def order_detail(request, id):
    """Order detail view"""
    order = get_object_or_404(Order, id=id, user=request.user)
    
    return render(request, 'restaurant/order_detail.html', {'order': order})


@login_required
def update_order_status(request, order_id):
    """Update order status (admin only)"""
    if not request.user.is_staff:
        return JsonResponse({'error': 'Permission denied'}, status=403)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        order = get_object_or_404(Order, id=order_id)
        order.status = new_status
        order.save()
        
        messages.success(request, f'Order #{order.id} status updated to {new_status}')
        
        # If order is completed or cancelled, free up the table
        if new_status in ['Completed', 'Cancelled'] and order.table:
            order.table.status = 'Available'
            order.table.save()
        
        return redirect('admin_dashboard')
    
    return redirect('admin_dashboard')


@login_required
def toggle_availability(request, menu_item_id):
    """Toggle menu item availability (admin only)"""
    if not request.user.is_staff:
        return JsonResponse({'error': 'Permission denied'}, status=403)
    
    menu_item = get_object_or_404(MenuItem, id=menu_item_id)
    menu_item.available = not menu_item.available
    menu_item.save()
    
    status = 'available' if menu_item.available else 'unavailable'
    messages.success(request, f'{menu_item.name} is now {status}')
    
    return redirect('admin_dashboard')


@login_required
def reservation(request):
    """Table reservation view"""
    available_tables = Table.objects.filter(status='Available')
    
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.user = request.user
            reservation.save()
            
            # Update table status
            table = reservation.table
            table.status = 'Reserved'
            table.save()
            
            messages.success(request, 'Table reserved successfully!')
            return redirect('dashboard')
    else:
        form = ReservationForm()
    
    context = {
        'form': form,
        'available_tables': available_tables,
    }
    return render(request, 'restaurant/reservation.html', context)


@login_required
def feedback(request):
    """Feedback submission view"""
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            
            messages.success(request, 'Thank you for your feedback!')
            return redirect('dashboard')
    else:
        form = FeedbackForm()
    
    return render(request, 'restaurant/feedback.html', {'form': form})


@login_required
def kitchen_display(request):
    """Kitchen Display System view - for kitchen staff"""
    if not request.user.is_staff:
        return redirect('dashboard')
    
    # Get active orders (not completed or cancelled)
    active_orders = Order.objects.filter(
        status__in=['Pending', 'Preparing', 'Ready']
    ).order_by('created_at')
    
    context = {
        'active_orders': active_orders,
    }
    return render(request, 'restaurant/kitchen_display.html', context)


@login_required
def notifications(request):
    """User notifications view"""
    notifications = Notification.objects.filter(user=request.user)
    unread_count = notifications.filter(is_read=False).count()
    
    # Mark all as read
    if request.method == 'POST':
        notifications.update(is_read=True)
        messages.success(request, 'All notifications marked as read')
        return redirect('notifications')
    
    context = {
        'notifications': notifications,
        'unread_count': unread_count,
    }
    return render(request, 'restaurant/notifications.html', context)


@login_required
def generate_qr(request):
    """Generate QR code for table ordering"""
    if not request.user.is_staff:
        return redirect('dashboard')
    
    tables = Table.objects.all()
    
    if request.method == 'POST':
        table_id = request.POST.get('table_id')
        table = get_object_or_404(Table, id=table_id)
        
        # Generate QR code URL - links to menu page
        qr_url = request.build_absolute_uri('/menu/')
        
        # Create QR code image
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_url)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save to BytesIO
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        return HttpResponse(buffer.getvalue(), content_type='image/png')
    
    context = {
        'tables': tables,
    }
    return render(request, 'restaurant/generate_qr.html', context)


def create_notification(user, notification_type, title, message):
    """Helper function to create notifications"""
    Notification.objects.create(
        user=user,
        notification_type=notification_type,
        title=title,
        message=message,
    )

