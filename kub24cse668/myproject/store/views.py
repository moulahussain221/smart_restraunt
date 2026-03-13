from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.utils import timezone
import uuid
from .models import Product, Cart, CartItem, Order, OrderItem, Payment
from .forms import ProductForm, CheckoutForm


# ============ Product Views ============

class ProductListView(ListView):
    """List all products with search and category filter."""
    model = Product
    template_name = 'store/product_list.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        queryset = Product.objects.all()
        search = self.request.GET.get('search')
        category = self.request.GET.get('category')
        
        if search:
            queryset = queryset.filter(Q(name__icontains=search) | Q(description__icontains=search))
        if category:
            queryset = queryset.filter(category=category)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Get unique categories (removes duplicates)
        categories = list(Product.objects.values_list('category', flat=True).distinct())
        categories = [c for c in categories if c]  # Remove empty categories
        context['categories'] = categories
        return context


class ProductDetailView(DetailView):
    """Product detail view."""
    model = Product
    template_name = 'store/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(CreateView):
    """Create new product."""
    model = Product
    form_class = ProductForm
    template_name = 'store/product_form.html'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        messages.success(self.request, 'Product created successfully!')
        return super().form_valid(form)


class ProductUpdateView(UpdateView):
    """Update product."""
    model = Product
    form_class = ProductForm
    template_name = 'store/product_form.html'

    def get_success_url(self):
        return reverse_lazy('product_detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, 'Product updated successfully!')
        return super().form_valid(form)


class ProductDeleteView(DeleteView):
    """Delete product."""
    model = Product
    template_name = 'store/product_confirm_delete.html'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        messages.success(self.request, 'Product deleted successfully!')
        return super().form_valid(form)


# ============ Cart Views ============

def get_or_create_cart(request):
    """Get existing cart or create new one."""
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        session_key = request.session.session_key
        if not session_key:
            request.session.create()
            session_key = request.session.session_key
        cart, created = Cart.objects.get_or_create(session_key=session_key)
    return cart


@login_required
def add_to_cart(request, product_id):
    """Add product to cart."""
    product = get_object_or_404(Product, id=product_id)
    cart = get_or_create_cart(request)
    
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    messages.success(request, f'{product.name} added to cart!')
    return redirect('cart_detail')


@login_required
def remove_from_cart(request, item_id):
    """Remove item from cart."""
    cart_item = get_object_or_404(CartItem, id=item_id)
    product_name = cart_item.product.name
    cart_item.delete()
    messages.success(request, f'{product_name} removed from cart!')
    return redirect('cart_detail')


@login_required
def update_cart_item(request, item_id):
    """Update cart item quantity."""
    cart_item = get_object_or_404(CartItem, id=item_id)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
    else:
        cart_item.delete()
    
    return redirect('cart_detail')


@login_required
def cart_detail(request):
    """View cart details."""
    cart = get_or_create_cart(request)
    return render(request, 'store/cart_detail.html', {'cart': cart})


@login_required
def clear_cart(request):
    """Clear all items from cart."""
    cart = get_or_create_cart(request)
    cart.items.all().delete()
    messages.success(request, 'Cart cleared!')
    return redirect('cart_detail')


# ============ Checkout & Payment Views ============

@login_required
def checkout(request):
    """Process checkout and create order."""
    cart = get_or_create_cart(request)
    
    if not cart.items.exists():
        messages.error(request, 'Your cart is empty!')
        return redirect('product_list')
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Create order
            order = Order.objects.create(
                user=request.user,
                total_amount=cart.total_price,
                shipping_address=form.cleaned_data['shipping_address']
            )
            
            # Create order items
            for item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    price=item.product.price
                )
                # Reduce stock
                item.product.stock -= item.quantity
                item.product.save()
            
            # Create payment
            payment = Payment.objects.create(
                order=order,
                payment_method=form.cleaned_data['payment_method'],
                amount=order.total_amount,
                status='completed',
                transaction_id=str(uuid.uuid4())
            )
            
            # Clear cart
            cart.items.all().delete()
            
            messages.success(request, f'Order #{order.id} placed successfully!')
            return redirect('order_confirmation', order_id=order.id)
    else:
        form = CheckoutForm()
    
    return render(request, 'store/checkout.html', {
        'cart': cart,
        'form': form
    })


@login_required
def order_confirmation(request, order_id):
    """Order confirmation page."""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    payment = order.payments.first()
    return render(request, 'store/order_confirmation.html', {
        'order': order,
        'payment': payment
    })


# ============ Order History Views ============

@login_required
def order_history(request):
    """View order history."""
    orders = Order.objects.filter(user=request.user)
    return render(request, 'store/order_history.html', {'orders': orders})


@login_required
def order_detail(request, order_id):
    """View order details."""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    payment = order.payments.first()
    return render(request, 'store/order_detail.html', {
        'order': order,
        'payment': payment
    })


# ============ Payment Management ============

@login_required
def payment_list(request):
    """View all payments."""
    payments = Payment.objects.filter(order__user=request.user)
    return render(request, 'store/payment_list.html', {'payments': payments})


@login_required
def payment_detail(request, payment_id):
    """View payment details."""
    payment = get_object_or_404(Payment, id=payment_id, order__user=request.user)
    return render(request, 'store/payment_detail.html', {'payment': payment})


# ============ Dashboard ============

@login_required
def dashboard(request):
    """User dashboard with orders and stats."""
    orders = Order.objects.filter(user=request.user)[:5]
    total_orders = Order.objects.filter(user=request.user).count()
    total_spent = sum(order.total_amount for order in Order.objects.filter(user=request.user))
    
    context = {
        'orders': orders,
        'total_orders': total_orders,
        'total_spent': total_spent,
    }
    return render(request, 'store/dashboard.html', context)


# ============ Authentication ============

def register(request):
    """User registration."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created! Please login.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})
