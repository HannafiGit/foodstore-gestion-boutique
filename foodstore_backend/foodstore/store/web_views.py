from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum, Count, Q, F, DecimalField
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal
import json

from foodstore.store.models import (
    Category, Product, Customer, Order, OrderItem,
    Invoice, Payment, Inventory
)
from foodstore.store.forms import (
    ProductForm, CustomerForm, OrderForm, PaymentForm,
    QuickOrderForm, SearchProductForm
)


@login_required
def dashboard(request):
    """Tableau de bord principal"""
    today = timezone.now().date()
    last_30_days = timezone.now() - timedelta(days=30)
    
    # Statistiques des commandes
    total_orders = Order.objects.count()
    today_orders = Order.objects.filter(created_at__date=today).count()
    completed_orders = Order.objects.filter(status='completed').count()
    pending_orders = Order.objects.filter(status='pending').count()
    
    # Chiffre d'affaires
    total_revenue = Order.objects.filter(status='completed').aggregate(
        total=Sum('total')
    )['total'] or Decimal('0')
    
    today_revenue = Order.objects.filter(
        created_at__date=today,
        status='completed'
    ).aggregate(total=Sum('total'))['total'] or Decimal('0')
    
    last_30_days_revenue = Order.objects.filter(
        created_at__gte=last_30_days,
        status='completed'
    ).aggregate(total=Sum('total'))['total'] or Decimal('0')
    
    # Produits
    total_products = Product.objects.filter(is_active=True).count()
    low_stock = Product.objects.filter(
        quantity__lte=F('min_stock_level'),
        is_active=True
    ).count()
    expiring_soon = Product.objects.filter(
        expiry_date__lte=today + timedelta(days=7),
        expiry_date__gte=today,
        is_active=True
    ).count()
    
    total_inventory_value = Product.objects.filter(
        is_active=True
    ).aggregate(
        total=Sum(F('quantity') * F('selling_price'), output_field=DecimalField())
    )['total'] or Decimal('0')
    
    # Clients
    total_customers = Customer.objects.filter(is_active=True).count()
    new_customers_today = Customer.objects.filter(created_at__date=today).count()
    
    # Paiements
    unpaid_orders = Order.objects.filter(payment_status='unpaid').count()
    unpaid_amount = Order.objects.filter(
        payment_status='unpaid'
    ).aggregate(total=Sum('total'))['total'] or Decimal('0')
    
    # Top produits vendus
    top_products = OrderItem.objects.values(
        'product__name'
    ).annotate(
        total_qty=Sum('quantity')
    ).order_by('-total_qty')[:5]
    
    # Clients fidèles
    loyal_customers = Customer.objects.filter(
        is_active=True
    ).order_by('-loyalty_points')[:5]
    
    # Commandes récentes
    recent_orders = Order.objects.all().order_by('-created_at')[:10]
    
    # Paiements du jour
    today_payments = Payment.objects.filter(
        created_at__date=today,
        status='completed'
    ).values('method').annotate(
        total=Sum('amount'),
        count=Count('id')
    )
    
    context = {
        'total_orders': total_orders,
        'today_orders': today_orders,
        'completed_orders': completed_orders,
        'pending_orders': pending_orders,
        'total_revenue': total_revenue,
        'today_revenue': today_revenue,
        'last_30_days_revenue': last_30_days_revenue,
        'total_products': total_products,
        'low_stock': low_stock,
        'expiring_soon': expiring_soon,
        'total_inventory_value': total_inventory_value,
        'total_customers': total_customers,
        'new_customers_today': new_customers_today,
        'unpaid_orders': unpaid_orders,
        'unpaid_amount': unpaid_amount,
        'top_products': top_products,
        'loyal_customers': loyal_customers,
        'recent_orders': recent_orders,
        'today_payments': today_payments,
    }
    
    return render(request, 'foodstore/dashboard.html', context)


@login_required
def products_list(request):
    """Liste des produits"""
    products = Product.objects.all()
    form = SearchProductForm(request.GET)
    
    if request.GET.get('search'):
        search_query = request.GET.get('search')
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(code__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    if request.GET.get('category'):
        products = products.filter(category_id=request.GET.get('category'))
    
    context = {
        'products': products,
        'form': form,
        'categories': Category.objects.all(),
    }
    return render(request, 'foodstore/products_list.html', context)


@login_required
def product_detail(request, pk):
    """Détails d'un produit"""
    product = get_object_or_404(Product, pk=pk)
    
    # Historique des mouvements
    inventory_history = Inventory.objects.filter(
        product=product
    ).order_by('-created_at')[:20]
    
    # Ordres incluant ce produit
    recent_orders = OrderItem.objects.filter(
        product=product
    ).select_related('order').order_by('-order__created_at')[:10]
    
    context = {
        'product': product,
        'inventory_history': inventory_history,
        'recent_orders': recent_orders,
    }
    return render(request, 'foodstore/product_detail.html', context)


@login_required
def product_create(request):
    """Créer un produit"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('web:product_list')
    else:
        form = ProductForm()
    
    return render(request, 'foodstore/product_form.html', {'form': form})


@login_required
def product_update(request, pk):
    """Modifier un produit"""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('web:product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'foodstore/product_form.html', {'form': form, 'product': product})


@login_required
def customers_list(request):
    """Liste des clients"""
    customers = Customer.objects.all()
    
    if request.GET.get('search'):
        search_query = request.GET.get('search')
        customers = customers.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(phone__icontains=search_query) |
            Q(email__icontains=search_query)
        )
    
    context = {
        'customers': customers,
    }
    return render(request, 'foodstore/customers_list.html', context)


@login_required
def customer_detail(request, pk):
    """Détails d'un client"""
    customer = get_object_or_404(Customer, pk=pk)
    
    # Commandes du client
    orders = customer.orders.all().order_by('-created_at')
    
    # Statistiques client
    total_orders = orders.count()
    total_spent = orders.filter(status='completed').aggregate(
        total=Sum('total')
    )['total'] or Decimal('0')
    
    context = {
        'customer': customer,
        'orders': orders,
        'total_orders': total_orders,
        'total_spent': total_spent,
    }
    return render(request, 'foodstore/customer_detail.html', context)


@login_required
def customer_create(request):
    """Créer un client"""
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('web:customer_list')
    else:
        form = CustomerForm()
    
    return render(request, 'foodstore/customer_form.html', {'form': form})


@login_required
def customer_update(request, pk):
    """Modifier un client"""
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect('web:customer_detail', pk=customer.pk)
    else:
        form = CustomerForm(instance=customer)
    
    return render(request, 'foodstore/customer_form.html', {'form': form, 'customer': customer})


@login_required
def orders_list(request):
    """Liste des commandes"""
    orders = Order.objects.all().order_by('-created_at')
    
    # Filtres
    if request.GET.get('status'):
        orders = orders.filter(status=request.GET.get('status'))
    
    if request.GET.get('payment_status'):
        orders = orders.filter(payment_status=request.GET.get('payment_status'))
    
    context = {
        'orders': orders,
        'statuses': Order._meta.get_field('status').choices,
        'payment_statuses': Order._meta.get_field('payment_status').choices,
    }
    return render(request, 'foodstore/orders_list.html', context)


@login_required
def order_detail(request, pk):
    """Détails d'une commande"""
    order = get_object_or_404(Order, pk=pk)
    
    # Articles de la commande
    items = order.items.all()
    
    # Paiements
    payments = order.payments.all()
    
    context = {
        'order': order,
        'items': items,
        'payments': payments,
    }
    return render(request, 'foodstore/order_detail.html', context)


@login_required
def order_create(request):
    """Créer une commande"""
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            from foodstore.store.signals import generate_order_number
            order.order_number = generate_order_number()
            order.subtotal = Decimal('0')
            order.total = Decimal('0')
            order.save()
            return redirect('web:order_detail', pk=order.pk)
    else:
        form = OrderForm()
    
    return render(request, 'foodstore/order_form.html', {'form': form})


@login_required
def order_add_item(request, order_id):
    """Ajouter un article à une commande"""
    order = get_object_or_404(Order, pk=order_id)
    
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        quantity = int(request.POST.get('quantity', 1))
        
        product = get_object_or_404(Product, pk=product_id)
        
        item, created = OrderItem.objects.get_or_create(
            order=order,
            product=product,
            defaults={'quantity': quantity, 'unit_price': product.selling_price}
        )
        
        if not created:
            item.quantity += quantity
            item.save()
        
        # Recalculer les totaux
        order.subtotal = sum(item.total for item in order.items.all())
        order.total = order.subtotal - order.discount_amount + order.tax_amount
        order.save(update_fields=['subtotal', 'total'])
        
        return redirect('web:order_detail', pk=order.pk)
    
    context = {
        'order': order,
        'products': Product.objects.filter(is_active=True),
    }
    return render(request, 'foodstore/order_add_item.html', context)


@login_required
def payment_create(request, order_id):
    """Enregistrer un paiement"""
    order = get_object_or_404(Order, pk=order_id)
    
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.order = order
            payment.save()
            
            # Mettre à jour le statut de paiement
            order.amount_paid += payment.amount
            if order.amount_paid >= order.total:
                order.payment_status = 'paid'
            elif order.amount_paid > 0:
                order.payment_status = 'partial'
            order.save(update_fields=['amount_paid', 'payment_status'])
            
            return redirect('web:order_detail', pk=order.pk)
    else:
        form = PaymentForm()
    
    context = {
        'form': form,
        'order': order,
    }
    return render(request, 'foodstore/payment_form.html', context)


@login_required
def reports(request):
    """Rapports et statistiques"""
    today = timezone.now().date()
    last_30_days = timezone.now() - timedelta(days=30)
    
    # Ventes par catégorie
    sales_by_category = OrderItem.objects.filter(
        order__status='completed'
    ).values('product__category__name').annotate(
        total_qty=Sum('quantity'),
        total_amount=Sum(F('quantity') * F('unit_price'), output_field=DecimalField())
    )
    
    # Ventes par jour (derniers 30 jours)
    sales_by_day = Order.objects.filter(
        created_at__gte=last_30_days,
        status='completed'
    ).extra(
        select={'date': 'DATE(created_at)'}
    ).values('date').annotate(
        count=Count('id'),
        total=Sum('total')
    ).order_by('date')
    
    # Paiements par méthode (aujourd'hui)
    payments_by_method = Payment.objects.filter(
        created_at__date=today,
        status='completed'
    ).values('method').annotate(
        count=Count('id'),
        total=Sum('amount')
    )
    
    # Top 10 produits
    top_products = OrderItem.objects.values(
        'product__name', 'product__code'
    ).annotate(
        qty=Sum('quantity'),
        revenue=Sum(F('quantity') * F('unit_price'), output_field=DecimalField())
    ).order_by('-qty')[:10]
    
    context = {
        'sales_by_category': sales_by_category,
        'sales_by_day': list(sales_by_day),
        'payments_by_method': payments_by_method,
        'top_products': top_products,
    }
    
    return render(request, 'foodstore/reports.html', context)
