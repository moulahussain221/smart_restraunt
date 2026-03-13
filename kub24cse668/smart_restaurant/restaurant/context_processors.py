from .models import MenuItem
from django.contrib.auth.models import User


def cart_context(request):
    """Context processor for cart functionality"""
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    for menu_item_id, quantity in cart.items():
        try:
            menu_item = MenuItem.objects.get(id=menu_item_id)
            item_total = menu_item.price * quantity
            cart_items.append({
                'menu_item': menu_item,
                'quantity': quantity,
                'total': item_total,
            })
            total += item_total
        except MenuItem.DoesNotExist:
            pass
    
    # Get notification count
    notification_count = 0
    if request.user.is_authenticated:
        from .models import Notification
        notification_count = Notification.objects.filter(
            user=request.user, 
            is_read=False
        ).count()
    
    return {
        'cart_items': cart_items,
        'cart_total': total,
        'cart_count': sum(cart.values()),
        'notification_count': notification_count,
    }

