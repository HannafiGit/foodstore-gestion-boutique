from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Count, Avg, F
from django.utils import timezone
from datetime import timedelta

from .models import Order, Product, Customer, Payment, Invoice

class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Retourne les statistiques du tableau de bord"""
        today = timezone.now().date()
        last_30_days = timezone.now() - timedelta(days=30)
        
        # Statistiques des commandes
        total_orders = Order.objects.count()
        today_orders = Order.objects.filter(created_at__date=today).count()
        
        # Chiffre d'affaires
        total_revenue = Order.objects.filter(status='completed').aggregate(
            total=Sum('total')
        )['total'] or 0
        
        today_revenue = Order.objects.filter(
            created_at__date=today,
            status='completed'
        ).aggregate(total=Sum('total'))['total'] or 0
        
        last_30_days_revenue = Order.objects.filter(
            created_at__gte=last_30_days,
            status='completed'
        ).aggregate(total=Sum('total'))['total'] or 0
        
        # Produits
        total_products = Product.objects.filter(is_active=True).count()
        low_stock = Product.objects.filter(
            quantity__lte=F('min_stock_level'),
            is_active=True
        ).count()
        
        total_inventory_value = Product.objects.filter(
            is_active=True
        ).aggregate(
            total=Sum(F('quantity') * F('selling_price'))
        )['total'] or 0
        
        # Clients
        total_customers = Customer.objects.filter(is_active=True).count()
        new_customers_today = Customer.objects.filter(
            created_at__date=today
        ).count()
        
        # Paiements
        unpaid_orders = Order.objects.filter(payment_status='unpaid').count()
        unpaid_amount = Order.objects.filter(
            payment_status='unpaid'
        ).aggregate(total=Sum('total'))['total'] or 0
        
        return Response({
            'orders': {
                'total': total_orders,
                'today': today_orders,
            },
            'revenue': {
                'total': str(total_revenue),
                'today': str(today_revenue),
                'last_30_days': str(last_30_days_revenue),
            },
            'products': {
                'total': total_products,
                'low_stock': low_stock,
                'inventory_value': str(total_inventory_value),
            },
            'customers': {
                'total': total_customers,
                'new_today': new_customers_today,
            },
            'payments': {
                'unpaid_count': unpaid_orders,
                'unpaid_amount': str(unpaid_amount),
            }
        })
