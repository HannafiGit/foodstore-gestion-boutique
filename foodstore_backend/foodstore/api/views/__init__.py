from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, Sum, Count
from django.utils import timezone
from datetime import timedelta

from foodstore.store.models import (
    Category, Product, Customer, Order, OrderItem,
    Invoice, Payment, Inventory, StockAdjustment, AdjustmentItem
)
from foodstore.api.serializers import (
    CategorySerializer, ProductListSerializer, ProductDetailSerializer,
    CustomerListSerializer, CustomerDetailSerializer,
    OrderListSerializer, OrderDetailSerializer, OrderItemSerializer,
    InvoiceListSerializer, InvoiceDetailSerializer,
    PaymentSerializer, InventorySerializer,
    StockAdjustmentListSerializer, StockAdjustmentDetailSerializer
)
from foodstore.api.permissions import IsAdminUser, CanManageInventory
import logging

logger = logging.getLogger(__name__)


# ============ CATEGORY ============
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']
    ordering = ['-created_at']
    
    @action(detail=False, methods=['get'])
    def active_categories(self, request):
        """Retourne les catégories actives"""
        categories = Category.objects.filter(is_active=True)
        serializer = self.get_serializer(categories, many=True)
        return Response(serializer.data)


# ============ PRODUCT ============
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_active', 'unit']
    search_fields = ['code', 'name', 'description']
    ordering_fields = ['name', 'selling_price', 'quantity', 'created_at']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action in ['retrieve', 'create', 'update', 'partial_update']:
            return ProductDetailSerializer
        return ProductListSerializer
    
    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        """Retourne les produits en stock bas"""
        low_stock_products = Product.objects.filter(
            quantity__lte=F('min_stock_level'),
            is_active=True
        )
        serializer = ProductListSerializer(low_stock_products, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def expiring_soon(self, request):
        """Retourne les produits expirant bientôt"""
        warning_date = timezone.now().date() + timedelta(days=7)
        expiring = Product.objects.filter(
            expiry_date__lte=warning_date,
            expiry_date__gte=timezone.now().date(),
            is_active=True
        )
        serializer = ProductDetailSerializer(expiring, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_stock(self, request, pk=None):
        """Ajoute du stock à un produit"""
        product = self.get_object()
        quantity = request.data.get('quantity', 0)
        
        try:
            quantity = int(quantity)
            if quantity <= 0:
                return Response(
                    {'error': 'La quantité doit être positive'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            product.quantity += quantity
            product.save()
            
            # Créer un mouvement d'inventaire
            Inventory.objects.create(
                product=product,
                quantity_change=quantity,
                movement_type='purchase',
                reference=request.data.get('reference', ''),
                notes=request.data.get('notes', '')
            )
            
            return Response({
                'message': f'Stock augmenté de {quantity}',
                'new_quantity': product.quantity
            })
        except ValueError:
            return Response(
                {'error': 'Quantité invalide'},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    @action(detail=True, methods=['post'])
    def remove_stock(self, request, pk=None):
        """Réduit le stock d'un produit"""
        product = self.get_object()
        quantity = request.data.get('quantity', 0)
        
        try:
            quantity = int(quantity)
            if quantity <= 0:
                return Response(
                    {'error': 'La quantité doit être positive'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if product.quantity < quantity:
                return Response(
                    {'error': 'Stock insuffisant'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            product.quantity -= quantity
            product.save()
            
            # Créer un mouvement d'inventaire
            Inventory.objects.create(
                product=product,
                quantity_change=-quantity,
                movement_type=request.data.get('movement_type', 'adjustment'),
                reference=request.data.get('reference', ''),
                notes=request.data.get('notes', '')
            )
            
            return Response({
                'message': f'Stock réduit de {quantity}',
                'new_quantity': product.quantity
            })
        except ValueError:
            return Response(
                {'error': 'Quantité invalide'},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Retourne les statistiques des produits"""
        total_products = Product.objects.filter(is_active=True).count()
        low_stock = Product.objects.filter(
            quantity__lte=F('min_stock_level'),
            is_active=True
        ).count()
        total_value = Product.objects.filter(
            is_active=True
        ).aggregate(
            total=Sum(F('quantity') * F('selling_price'))
        )['total'] or 0
        
        return Response({
            'total_products': total_products,
            'low_stock_count': low_stock,
            'total_inventory_value': str(total_value)
        })


# ============ CUSTOMER ============
class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['first_name', 'last_name', 'phone', 'email']
    ordering_fields = ['first_name', 'total_spent', 'created_at']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action in ['retrieve', 'create', 'update', 'partial_update']:
            return CustomerDetailSerializer
        return CustomerListSerializer
    
    @action(detail=False, methods=['post'])
    def search_by_phone(self, request):
        """Recherche un client par téléphone"""
        phone = request.data.get('phone', '')
        try:
            customer = Customer.objects.get(phone=phone)
            serializer = CustomerDetailSerializer(customer)
            return Response(serializer.data)
        except Customer.DoesNotExist:
            return Response(
                {'error': 'Client non trouvé'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['get'])
    def orders(self, request, pk=None):
        """Retourne les commandes d'un client"""
        customer = self.get_object()
        orders = customer.orders.all()
        serializer = OrderListSerializer(orders, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_loyalty_points(self, request, pk=None):
        """Ajoute des points de fidélité"""
        customer = self.get_object()
        points = request.data.get('points', 0)
        
        try:
            points = int(points)
            customer.loyalty_points += points
            customer.save()
            return Response({
                'message': f'{points} points ajoutés',
                'total_points': customer.loyalty_points
            })
        except ValueError:
            return Response(
                {'error': 'Points invalides'},
                status=status.HTTP_400_BAD_REQUEST
            )


# ============ ORDER ============
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'payment_status', 'customer']
    ordering_fields = ['order_number', 'created_at', 'total']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action in ['retrieve', 'create', 'update', 'partial_update']:
            return OrderDetailSerializer
        return OrderListSerializer
    
    def perform_create(self, serializer):
        """Crée une commande avec un numéro unique"""
        from foodstore.store.signals import generate_order_number
        order_number = generate_order_number()
        serializer.save(order_number=order_number)
    
    @action(detail=True, methods=['post'])
    def mark_as_completed(self, request, pk=None):
        """Marque la commande comme complétée"""
        order = self.get_object()
        order.status = 'completed'
        order.save()
        return Response({'message': 'Commande complétée'})
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Annule une commande"""
        order = self.get_object()
        order.status = 'cancelled'
        order.save()
        return Response({'message': 'Commande annulée'})
    
    @action(detail=False, methods=['get'])
    def today_orders(self, request):
        """Retourne les commandes du jour"""
        today = timezone.now().date()
        orders = Order.objects.filter(created_at__date=today)
        serializer = OrderListSerializer(orders, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Retourne les statistiques des commandes"""
        today = timezone.now().date()
        
        total_orders = Order.objects.count()
        today_orders = Order.objects.filter(created_at__date=today).count()
        completed_orders = Order.objects.filter(status='completed').count()
        pending_orders = Order.objects.filter(status='pending').count()
        
        total_revenue = Order.objects.filter(
            status='completed'
        ).aggregate(total=Sum('total'))['total'] or 0
        
        today_revenue = Order.objects.filter(
            created_at__date=today,
            status='completed'
        ).aggregate(total=Sum('total'))['total'] or 0
        
        return Response({
            'total_orders': total_orders,
            'today_orders': today_orders,
            'completed_orders': completed_orders,
            'pending_orders': pending_orders,
            'total_revenue': str(total_revenue),
            'today_revenue': str(today_revenue)
        })


# ============ INVOICE ============
class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceListSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status']
    ordering_fields = ['invoice_number', 'issue_date']
    ordering = ['-issue_date']
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return InvoiceDetailSerializer
        return InvoiceListSerializer
    
    @action(detail=True, methods=['post'])
    def mark_as_paid(self, request, pk=None):
        """Marque la facture comme payée"""
        invoice = self.get_object()
        invoice.status = 'paid'
        invoice.save()
        return Response({'message': 'Facture marquée comme payée'})


# ============ PAYMENT ============
class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['method', 'status', 'order']
    ordering_fields = ['created_at', 'amount']
    ordering = ['-created_at']
    
    @action(detail=False, methods=['get'])
    def daily_summary(self, request):
        """Résumé des paiements du jour par méthode"""
        today = timezone.now().date()
        payments = Payment.objects.filter(
            created_at__date=today,
            status='completed'
        )
        
        summary = payments.values('method').annotate(
            total=Sum('amount'),
            count=Count('id')
        )
        
        return Response(summary)


from django.db.models import F, Sum, F

