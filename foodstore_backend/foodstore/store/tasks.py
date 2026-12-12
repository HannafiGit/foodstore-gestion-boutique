from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
from .models import Product, Invoice
import logging

logger = logging.getLogger(__name__)

@shared_task
def generate_daily_reports():
    """Génère les rapports quotidiens"""
    logger.info("Génération des rapports quotidiens...")
    # À implémenter avec la logique de rapport
    return "Rapports générés avec succès"

@shared_task
def check_expiry_dates():
    """Vérifie les dates d'expiration des produits"""
    logger.info("Vérification des dates d'expiration...")
    warning_date = timezone.now().date() + timedelta(days=7)
    
    expiring_products = Product.objects.filter(
        expiry_date__lte=warning_date,
        expiry_date__gte=timezone.now().date(),
        is_active=True
    )
    
    if expiring_products.exists():
        products_list = "\n".join([f"- {p.name} (Expire le {p.expiry_date})" for p in expiring_products])
        logger.warning(f"Produits expirant bientôt:\n{products_list}")
    
    return f"Vérification complète: {expiring_products.count()} produits expireront bientôt"

@shared_task
def low_stock_alerts():
    """Alerte pour les stocks bas"""
    logger.info("Vérification des stocks bas...")
    low_stock_products = Product.objects.filter(
        quantity__lte=Product._meta.get_field('min_stock_level'),
        is_active=True
    )
    
    if low_stock_products.exists():
        products_list = "\n".join([f"- {p.name} (Stock actuel: {p.quantity})" for p in low_stock_products])
        logger.warning(f"Stocks bas détectés:\n{products_list}")
    
    return f"Alerte complète: {low_stock_products.count()} produits en stock bas"

@shared_task
def send_payment_reminder():
    """Envoie des rappels de paiement"""
    logger.info("Envoi des rappels de paiement...")
    # À implémenter avec la logique d'envoi
    return "Rappels de paiement envoyés"
