from django.urls import path
from foodstore.store import web_views

app_name = 'web'

urlpatterns = [
    # Dashboard
    path('', web_views.dashboard, name='dashboard'),
    
    # Produits
    path('products/', web_views.products_list, name='product_list'),
    path('products/<uuid:pk>/', web_views.product_detail, name='product_detail'),
    path('products/create/', web_views.product_create, name='product_create'),
    path('products/<uuid:pk>/edit/', web_views.product_update, name='product_update'),
    
    # Clients
    path('customers/', web_views.customers_list, name='customer_list'),
    path('customers/<uuid:pk>/', web_views.customer_detail, name='customer_detail'),
    path('customers/create/', web_views.customer_create, name='customer_create'),
    path('customers/<uuid:pk>/edit/', web_views.customer_update, name='customer_update'),
    
    # Commandes
    path('orders/', web_views.orders_list, name='order_list'),
    path('orders/<uuid:pk>/', web_views.order_detail, name='order_detail'),
    path('orders/create/', web_views.order_create, name='order_create'),
    path('orders/<uuid:order_id>/add-item/', web_views.order_add_item, name='order_add_item'),
    
    # Paiements
    path('orders/<uuid:order_id>/payment/', web_views.payment_create, name='payment_create'),
    
    # Rapports
    path('reports/', web_views.reports, name='reports'),
]
