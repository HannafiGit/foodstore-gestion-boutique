from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Category, Product, Customer, Order, OrderItem,
    Invoice, Payment, Inventory, StockAdjustment, AdjustmentItem
)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('id', 'created_at', 'updated_at')
    fieldsets = (
        ('Informations', {
            'fields': ('id', 'name', 'description', 'image')
        }),
        ('Statut', {
            'fields': ('is_active',)
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'category', 'selling_price', 'quantity', 'stock_status', 'is_active')
    list_filter = ('category', 'is_active', 'created_at')
    search_fields = ('code', 'name', 'description')
    readonly_fields = ('id', 'created_at', 'updated_at', 'profit_margin')
    fieldsets = (
        ('Informations', {
            'fields': ('id', 'code', 'name', 'category', 'description', 'image')
        }),
        ('Tarification', {
            'fields': ('purchase_price', 'selling_price', 'discount_price', 'profit_margin')
        }),
        ('Inventaire', {
            'fields': ('quantity', 'min_stock_level', 'unit', 'expiry_date')
        }),
        ('Statut', {
            'fields': ('is_active',)
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def stock_status(self, obj):
        if obj.is_low_stock:
            return format_html(
                '<span style="color: red; font-weight: bold;">Stock bas ⚠️</span>'
            )
        return format_html(
            '<span style="color: green;">OK ✓</span>'
        )
    stock_status.short_description = 'Statut du stock'


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'email', 'total_spent', 'loyalty_points', 'is_active')
    list_filter = ('is_active', 'gender', 'created_at')
    search_fields = ('first_name', 'last_name', 'phone', 'email')
    readonly_fields = ('id', 'created_at', 'updated_at', 'total_spent', 'loyalty_points')
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('id', 'first_name', 'last_name', 'phone', 'email', 'gender', 'date_of_birth')
        }),
        ('Adresse', {
            'fields': ('address', 'city', 'postal_code'),
            'classes': ('collapse',)
        }),
        ('Fidélité', {
            'fields': ('loyalty_points', 'total_spent')
        }),
        ('Statut', {
            'fields': ('is_active',)
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    fields = ('product', 'quantity', 'unit_price', 'discount', 'total')
    readonly_fields = ('total',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'customer', 'status', 'payment_status', 'total', 'created_at')
    list_filter = ('status', 'payment_status', 'created_at')
    search_fields = ('order_number', 'customer__first_name', 'customer__last_name')
    readonly_fields = ('id', 'order_number', 'created_at', 'updated_at', 'remaining_amount', 'item_count')
    inlines = [OrderItemInline]
    fieldsets = (
        ('Commande', {
            'fields': ('id', 'order_number', 'customer', 'status', 'item_count')
        }),
        ('Montants', {
            'fields': ('subtotal', 'discount_amount', 'tax_amount', 'total', 'amount_paid', 'remaining_amount')
        }),
        ('Paiement', {
            'fields': ('payment_status',)
        }),
        ('Notes', {
            'fields': ('notes',),
            'classes': ('collapse',)
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'order', 'status', 'issue_date', 'total')
    list_filter = ('status', 'issue_date')
    search_fields = ('invoice_number', 'order__order_number')
    readonly_fields = ('id', 'issue_date', 'created_at', 'updated_at')
    fieldsets = (
        ('Facture', {
            'fields': ('id', 'invoice_number', 'order', 'status')
        }),
        ('Dates', {
            'fields': ('issue_date', 'due_date')
        }),
        ('Montants', {
            'fields': ('subtotal', 'tax_amount', 'total')
        }),
        ('Notes', {
            'fields': ('notes',),
            'classes': ('collapse',)
        }),
        ('Dates système', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('order', 'amount', 'method', 'status', 'created_at')
    list_filter = ('method', 'status', 'created_at')
    search_fields = ('order__order_number', 'reference')
    readonly_fields = ('id', 'created_at', 'updated_at')
    fieldsets = (
        ('Paiement', {
            'fields': ('id', 'order', 'amount', 'method', 'status')
        }),
        ('Détails', {
            'fields': ('reference', 'notes'),
            'classes': ('collapse',)
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ('product', 'movement_type', 'quantity_change', 'created_at')
    list_filter = ('movement_type', 'created_at')
    search_fields = ('product__name', 'reference')
    readonly_fields = ('id', 'created_at', 'updated_at')
    fieldsets = (
        ('Mouvement', {
            'fields': ('id', 'product', 'movement_type', 'quantity_change')
        }),
        ('Référence', {
            'fields': ('reference', 'notes')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class AdjustmentItemInline(admin.TabularInline):
    model = AdjustmentItem
    extra = 1
    fields = ('product', 'current_quantity', 'adjusted_quantity', 'quantity_difference', 'reason')
    readonly_fields = ('quantity_difference',)


@admin.register(StockAdjustment)
class StockAdjustmentAdmin(admin.ModelAdmin):
    list_display = ('adjustment_number', 'status', 'reason', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('adjustment_number', 'reason')
    readonly_fields = ('id', 'adjustment_number', 'created_at', 'updated_at')
    inlines = [AdjustmentItemInline]
    fieldsets = (
        ('Ajustement', {
            'fields': ('id', 'adjustment_number', 'status')
        }),
        ('Raison', {
            'fields': ('reason', 'notes')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
