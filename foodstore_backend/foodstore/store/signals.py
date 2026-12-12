from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from .models import Order, OrderItem, Invoice, Payment, Inventory
import logging

logger = logging.getLogger(__name__)

@receiver(post_save, sender=Order)
def update_customer_total_spent(sender, instance, created, **kwargs):
    """Met à jour la dépense totale du client"""
    if instance.customer and instance.status == 'completed':
        total = Order.objects.filter(
            customer=instance.customer,
            status='completed'
        ).aggregate(total=Sum('total'))['total'] or 0
        instance.customer.total_spent = total
        instance.customer.save(update_fields=['total_spent'])

@receiver(post_save, sender=OrderItem)
def update_order_total(sender, instance, created, **kwargs):
    """Recalcule le total de la commande après modification d'un article"""
    order = instance.order
    subtotal = sum(item.total for item in order.items.all())
    order.subtotal = subtotal
    order.total = subtotal - order.discount_amount + order.tax_amount
    order.save(update_fields=['subtotal', 'total'])

@receiver(post_save, sender=Payment)
def update_payment_status(sender, instance, created, **kwargs):
    """Met à jour le statut de paiement de la commande"""
    if instance.status == 'completed':
        order = instance.order
        order.amount_paid += instance.amount
        
        if order.amount_paid >= order.total:
            order.payment_status = 'paid'
        elif order.amount_paid > 0:
            order.payment_status = 'partial'
        
        order.save(update_fields=['amount_paid', 'payment_status'])

@receiver(post_save, sender=Order)
def create_invoice(sender, instance, created, **kwargs):
    """Crée une facture automatiquement pour les commandes confirmées"""
    if instance.status == 'confirmed' and not hasattr(instance, 'invoice'):
        from datetime import timedelta
        from django.utils.timezone import now
        
        invoice_number = f"INV-{instance.order_number}"
        due_date = now().date() + timedelta(days=30)
        
        Invoice.objects.create(
            invoice_number=invoice_number,
            order=instance,
            status='issued',
            subtotal=instance.subtotal,
            tax_amount=instance.tax_amount,
            total=instance.total,
            due_date=due_date
        )
        logger.info(f"Facture créée: {invoice_number}")

from django.db.models import Sum

def generate_order_number():
    """Génère un numéro de commande unique"""
    from django.utils import timezone
    now = timezone.now()
    order_count = Order.objects.filter(
        created_at__date=now.date()
    ).count() + 1
    return f"ORD-{now.strftime('%Y%m%d')}-{order_count:04d}"
