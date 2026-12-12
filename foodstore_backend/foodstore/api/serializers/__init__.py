from rest_framework import serializers
from foodstore.store.models import (
    Category, Product, Customer, Order, OrderItem,
    Invoice, Payment, Inventory, StockAdjustment, AdjustmentItem
)

# ============ CATEGORY ============
class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'image', 'is_active', 'product_count', 'created_at']
        read_only_fields = ['id', 'created_at']
    
    def get_product_count(self, obj):
        return obj.products.filter(is_active=True).count()


# ============ PRODUCT ============
class ProductListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    is_low_stock = serializers.BooleanField(read_only=True)
    profit_margin = serializers.FloatField(read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'code', 'name', 'category', 'category_name',
            'selling_price', 'quantity', 'unit', 'is_low_stock',
            'profit_margin', 'is_active', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class ProductDetailSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    is_low_stock = serializers.BooleanField(read_only=True)
    profit_margin = serializers.FloatField(read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'code', 'name', 'category', 'category_name',
            'description', 'image', 'purchase_price', 'selling_price',
            'discount_price', 'quantity', 'min_stock_level', 'unit',
            'is_active', 'expiry_date', 'is_low_stock', 'profit_margin',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


# ============ CUSTOMER ============
class CustomerListSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)
    
    class Meta:
        model = Customer
        fields = [
            'id', 'first_name', 'last_name', 'full_name',
            'phone', 'email', 'loyalty_points', 'total_spent',
            'is_active', 'created_at'
        ]
        read_only_fields = ['id', 'loyalty_points', 'total_spent', 'created_at']


class CustomerDetailSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)
    
    class Meta:
        model = Customer
        fields = [
            'id', 'first_name', 'last_name', 'full_name',
            'phone', 'email', 'gender', 'date_of_birth',
            'address', 'city', 'postal_code',
            'loyalty_points', 'total_spent', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'loyalty_points', 'total_spent', 'created_at', 'updated_at']


# ============ ORDER ============
class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_code = serializers.CharField(source='product.code', read_only=True)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = OrderItem
        fields = [
            'id', 'product', 'product_name', 'product_code',
            'quantity', 'unit_price', 'discount', 'subtotal', 'total'
        ]
        read_only_fields = ['id', 'subtotal', 'total']


class OrderListSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.full_name', read_only=True)
    item_count = serializers.IntegerField(read_only=True)
    remaining_amount = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'customer', 'customer_name',
            'status', 'payment_status', 'total', 'amount_paid',
            'remaining_amount', 'item_count', 'created_at'
        ]
        read_only_fields = ['id', 'order_number', 'created_at']


class OrderDetailSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    customer_name = serializers.CharField(source='customer.full_name', read_only=True)
    item_count = serializers.IntegerField(read_only=True)
    remaining_amount = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'customer', 'customer_name',
            'status', 'payment_status', 'subtotal', 'discount_amount',
            'tax_amount', 'total', 'amount_paid', 'remaining_amount',
            'items', 'item_count', 'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'order_number', 'created_at', 'updated_at',
            'remaining_amount', 'item_count'
        ]


# ============ INVOICE ============
class InvoiceListSerializer(serializers.ModelSerializer):
    order_number = serializers.CharField(source='order.order_number', read_only=True)
    customer_name = serializers.CharField(source='order.customer.full_name', read_only=True)
    
    class Meta:
        model = Invoice
        fields = [
            'id', 'invoice_number', 'order', 'order_number',
            'customer_name', 'status', 'issue_date', 'due_date',
            'total', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class InvoiceDetailSerializer(serializers.ModelSerializer):
    order_number = serializers.CharField(source='order.order_number', read_only=True)
    customer_name = serializers.CharField(source='order.customer.full_name', read_only=True)
    items = serializers.SerializerMethodField()
    
    class Meta:
        model = Invoice
        fields = [
            'id', 'invoice_number', 'order', 'order_number',
            'customer_name', 'status', 'issue_date', 'due_date',
            'subtotal', 'tax_amount', 'total', 'items', 'notes',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_items(self, obj):
        items = OrderItem.objects.filter(order=obj.order)
        return OrderItemSerializer(items, many=True).data


# ============ PAYMENT ============
class PaymentSerializer(serializers.ModelSerializer):
    order_number = serializers.CharField(source='order.order_number', read_only=True)
    
    class Meta:
        model = Payment
        fields = [
            'id', 'order', 'order_number', 'amount', 'method',
            'status', 'reference', 'notes', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


# ============ INVENTORY ============
class InventorySerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_code = serializers.CharField(source='product.code', read_only=True)
    
    class Meta:
        model = Inventory
        fields = [
            'id', 'product', 'product_name', 'product_code',
            'quantity_change', 'movement_type', 'reference',
            'notes', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


# ============ STOCK ADJUSTMENT ============
class AdjustmentItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    quantity_difference = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = AdjustmentItem
        fields = [
            'id', 'product', 'product_name', 'current_quantity',
            'adjusted_quantity', 'quantity_difference', 'reason'
        ]
        read_only_fields = ['id']


class StockAdjustmentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockAdjustment
        fields = [
            'id', 'adjustment_number', 'status', 'reason',
            'created_at'
        ]
        read_only_fields = ['id', 'adjustment_number', 'created_at']


class StockAdjustmentDetailSerializer(serializers.ModelSerializer):
    items = AdjustmentItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = StockAdjustment
        fields = [
            'id', 'adjustment_number', 'status', 'reason',
            'items', 'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'adjustment_number', 'created_at', 'updated_at']
