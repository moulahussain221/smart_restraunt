"""
URL configuration for smart_restaurant project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from restaurant import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('menu/', views.menu, name='menu'),
    path('menu/<int:id>/', views.menu_detail, name='menu_detail'),
    path('cart/', views.cart, name='cart'),
    path('add-to-cart/<int:menu_item_id>/', views.add_to_cart, name='add_to_cart'),
    path('update-cart/<int:menu_item_id>/', views.update_cart, name='update_cart'),
    path('remove-from-cart/<int:menu_item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.orders, name='orders'),
    path('order/<int:id>/', views.order_detail, name='order_detail'),
    path('reservation/', views.reservation, name='reservation'),
    path('feedback/', views.feedback, name='feedback'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('update-order-status/<int:order_id>/', views.update_order_status, name='update_order_status'),
    path('toggle-availability/<int:menu_item_id>/', views.toggle_availability, name='toggle_availability'),
    path('search/', views.search_menu, name='search_menu'),
    path('kitchen-display/', views.kitchen_display, name='kitchen_display'),
    path('notifications/', views.notifications, name='notifications'),
    path('generate-qr/', views.generate_qr, name='generate_qr'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

