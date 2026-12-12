from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
import uuid

class TimeStampedModel(models.Model):
    """Modèle abstrait avec timestamps"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("Créé le"))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_("Mis à jour le"))
    
    class Meta:
        abstract = True


class Category(TimeStampedModel):
    """Catégories de produits alimentaires"""
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name=_("Nom"),
        db_index=True
    )
    description = models.TextField(
        blank=True,
        verbose_name=_("Description")
    )
    image = models.ImageField(
        upload_to='categories/',
        blank=True,
        null=True,
        verbose_name=_("Image")
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_("Actif"),
        db_index=True
    )
    
    class Meta:
        verbose_name = _("Catégorie")
        verbose_name_plural = _("Catégories")
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Product(TimeStampedModel):
    """Produits alimentaires"""
    UNIT_CHOICES = [
        ('kg', _('Kilogramme')),
        ('g', _('Gramme')),
        ('l', _('Litre')),
        ('ml', _('Millilitre')),
        ('piece', _('Pièce')),
        ('pack', _('Paquet')),
    ]
    
    code = models.CharField(
        max_length=50,
        unique=True,
        verbose_name=_("Code produit"),
        db_index=True,
        help_text=_("Code-barres ou SKU")
    )
    name = models.CharField(
        max_length=255,
        verbose_name=_("Nom"),
        db_index=True
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name=_("Catégorie")
    )
    description = models.TextField(
        blank=True,
        verbose_name=_("Description")
    )
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name=_("Image")
    )
    
    # Pricing
    purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name=_("Prix d'achat")
    )
    selling_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name=_("Prix de vente")
    )
    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        validators=[MinValueValidator(0)],
        verbose_name=_("Prix réduit")
    )
    
    # Inventory
    quantity = models.PositiveIntegerField(
        default=0,
        verbose_name=_("Quantité en stock")
    )
    min_stock_level = models.PositiveIntegerField(
        default=10,
        verbose_name=_("Niveau minimum")
    )
    unit = models.CharField(
        max_length=10,
        choices=UNIT_CHOICES,
        default='piece',
        verbose_name=_("Unité")
    )
    
    # Status
    is_active = models.BooleanField(
        default=True,
        verbose_name=_("Actif"),
        db_index=True
    )
    expiry_date = models.DateField(
        blank=True,
        null=True,
        verbose_name=_("Date d'expiration")
    )
    
    class Meta:
        verbose_name = _("Produit")
        verbose_name_plural = _("Produits")
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['code', 'is_active']),
            models.Index(fields=['category', 'is_active']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.code})"
    
    @property
    def profit_margin(self):
        """Calcule la marge bénéficiaire"""
        if self.purchase_price == 0:
            return 0
        return ((self.selling_price - self.purchase_price) / self.purchase_price) * 100
    
    @property
    def is_low_stock(self):
        """Vérifie si le stock est bas"""
        return self.quantity <= self.min_stock_level


class Customer(TimeStampedModel):
    """Clients"""
    GENDER_CHOICES = [
        ('M', _('Homme')),
        ('F', _('Femme')),
    ]
    
    first_name = models.CharField(
        max_length=100,
        verbose_name=_("Prénom")
    )
    last_name = models.CharField(
        max_length=100,
        verbose_name=_("Nom")
    )
    phone = models.CharField(
        max_length=20,
        unique=True,
        verbose_name=_("Téléphone"),
        db_index=True
    )
    email = models.EmailField(
        blank=True,
        verbose_name=_("Email")
    )
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
        blank=True,
        verbose_name=_("Genre")
    )
    date_of_birth = models.DateField(
        blank=True,
        null=True,
        verbose_name=_("Date de naissance")
    )
    
    # Address
    address = models.TextField(
        blank=True,
        verbose_name=_("Adresse")
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name=_("Ville")
    )
    postal_code = models.CharField(
        max_length=10,
        blank=True,
        verbose_name=_("Code postal")
    )
    
    # Loyalty
    loyalty_points = models.PositiveIntegerField(
        default=0,
        verbose_name=_("Points de fidélité")
    )
    total_spent = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        verbose_name=_("Dépense totale")
    )
    
    is_active = models.BooleanField(
        default=True,
        verbose_name=_("Actif"),
        db_index=True
    )
    
    class Meta:
        verbose_name = _("Client")
        verbose_name_plural = _("Clients")
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['phone']),
            models.Index(fields=['is_active']),
        ]
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Order(TimeStampedModel):
    """Commandes"""
    STATUS_CHOICES = [
        ('pending', _('En attente')),
        ('confirmed', _('Confirmée')),
        ('processing', _('En cours de traitement')),
        ('completed', _('Complétée')),
        ('cancelled', _('Annulée')),
    ]
    
    PAYMENT_STATUS_CHOICES = [
        ('unpaid', _('Non payée')),
        ('partial', _('Partiellement payée')),
        ('paid', _('Payée')),
    ]
    
    order_number = models.CharField(
        max_length=50,
        unique=True,
        verbose_name=_("Numéro de commande"),
        db_index=True
    )
    customer = models.ForeignKey(
        Customer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='orders',
        verbose_name=_("Client")
    )
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name=_("Statut"),
        db_index=True
    )
    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS_CHOICES,
        default='unpaid',
        verbose_name=_("Statut de paiement")
    )
    
    # Amounts
    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name=_("Sous-total")
    )
    discount_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name=_("Réduction")
    )
    tax_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name=_("Taxe")
    )
    total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name=_("Total")
    )
    
    # Payment
    amount_paid = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name=_("Montant payé")
    )
    
    # Notes
    notes = models.TextField(
        blank=True,
        verbose_name=_("Notes")
    )
    
    class Meta:
        verbose_name = _("Commande")
        verbose_name_plural = _("Commandes")
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['order_number']),
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['payment_status']),
        ]
    
    def __str__(self):
        return self.order_number
    
    @property
    def remaining_amount(self):
        """Montant restant à payer"""
        return self.total - self.amount_paid
    
    @property
    def item_count(self):
        """Nombre d'articles dans la commande"""
        return self.items.count()


class OrderItem(TimeStampedModel):
    """Articles de commande"""
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name=_("Commande")
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        verbose_name=_("Produit")
    )
    
    quantity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        verbose_name=_("Quantité")
    )
    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_("Prix unitaire")
    )
    discount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name=_("Réduction")
    )
    
    class Meta:
        verbose_name = _("Article de commande")
        verbose_name_plural = _("Articles de commande")
        ordering = ['order', 'created_at']
        unique_together = ('order', 'product')
    
    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
    
    @property
    def subtotal(self):
        """Total avant réduction"""
        return self.quantity * self.unit_price
    
    @property
    def total(self):
        """Total après réduction"""
        return self.subtotal - self.discount


class Invoice(TimeStampedModel):
    """Factures"""
    STATUS_CHOICES = [
        ('draft', _('Brouillon')),
        ('issued', _('Émise')),
        ('paid', _('Payée')),
        ('cancelled', _('Annulée')),
    ]
    
    invoice_number = models.CharField(
        max_length=50,
        unique=True,
        verbose_name=_("Numéro de facture"),
        db_index=True
    )
    order = models.OneToOneField(
        Order,
        on_delete=models.PROTECT,
        related_name='invoice',
        verbose_name=_("Commande")
    )
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft',
        verbose_name=_("Statut")
    )
    
    issue_date = models.DateField(
        auto_now_add=True,
        verbose_name=_("Date d'émission")
    )
    due_date = models.DateField(
        verbose_name=_("Date d'échéance")
    )
    
    # Amounts (copied from order)
    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name=_("Sous-total")
    )
    tax_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_("Taxe")
    )
    total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name=_("Total")
    )
    
    notes = models.TextField(
        blank=True,
        verbose_name=_("Notes")
    )
    
    class Meta:
        verbose_name = _("Facture")
        verbose_name_plural = _("Factures")
        ordering = ['-issue_date']
        indexes = [
            models.Index(fields=['invoice_number']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return self.invoice_number


class Payment(TimeStampedModel):
    """Paiements"""
    PAYMENT_METHOD_CHOICES = [
        ('cash', _('Espèces')),
        ('card', _('Carte bancaire')),
        ('check', _('Chèque')),
        ('transfer', _('Virement')),
        ('mobile_money', _('Mobile Money')),
    ]
    
    STATUS_CHOICES = [
        ('pending', _('En attente')),
        ('completed', _('Complété')),
        ('failed', _('Échoué')),
        ('refunded', _('Remboursé')),
    ]
    
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='payments',
        verbose_name=_("Commande")
    )
    
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name=_("Montant")
    )
    method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        verbose_name=_("Méthode de paiement")
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name=_("Statut"),
        db_index=True
    )
    
    reference = models.CharField(
        max_length=100,
        blank=True,
        verbose_name=_("Référence"),
        help_text=_("Numéro de transaction ou de chèque")
    )
    
    notes = models.TextField(
        blank=True,
        verbose_name=_("Notes")
    )
    
    class Meta:
        verbose_name = _("Paiement")
        verbose_name_plural = _("Paiements")
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['order', 'status']),
            models.Index(fields=['method', 'status']),
        ]
    
    def __str__(self):
        return f"Payment {self.id} - {self.amount}"


class Inventory(TimeStampedModel):
    """Historique de l'inventaire"""
    MOVEMENT_TYPE_CHOICES = [
        ('purchase', _('Achat')),
        ('sale', _('Vente')),
        ('adjustment', _('Ajustement')),
        ('return', _('Retour')),
        ('damage', _('Dommage')),
    ]
    
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='inventory_movements',
        verbose_name=_("Produit")
    )
    
    quantity_change = models.IntegerField(
        verbose_name=_("Changement de quantité")
    )
    movement_type = models.CharField(
        max_length=20,
        choices=MOVEMENT_TYPE_CHOICES,
        verbose_name=_("Type de mouvement")
    )
    
    reference = models.CharField(
        max_length=100,
        blank=True,
        verbose_name=_("Référence"),
        help_text=_("Numéro de commande ou d'ajustement")
    )
    
    notes = models.TextField(
        blank=True,
        verbose_name=_("Notes")
    )
    
    class Meta:
        verbose_name = _("Mouvement d'inventaire")
        verbose_name_plural = _("Mouvements d'inventaire")
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['product', 'movement_type']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.product.name} - {self.movement_type}"


class StockAdjustment(TimeStampedModel):
    """Ajustements de stock"""
    STATUS_CHOICES = [
        ('pending', _('En attente')),
        ('approved', _('Approuvée')),
        ('rejected', _('Rejetée')),
    ]
    
    adjustment_number = models.CharField(
        max_length=50,
        unique=True,
        verbose_name=_("Numéro d'ajustement"),
        db_index=True
    )
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name=_("Statut")
    )
    
    reason = models.CharField(
        max_length=255,
        verbose_name=_("Raison")
    )
    
    notes = models.TextField(
        blank=True,
        verbose_name=_("Notes")
    )
    
    class Meta:
        verbose_name = _("Ajustement de stock")
        verbose_name_plural = _("Ajustements de stock")
        ordering = ['-created_at']
    
    def __str__(self):
        return self.adjustment_number


class AdjustmentItem(models.Model):
    """Articles d'ajustement"""
    adjustment = models.ForeignKey(
        StockAdjustment,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name=_("Ajustement")
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        verbose_name=_("Produit")
    )
    
    current_quantity = models.PositiveIntegerField(
        verbose_name=_("Quantité actuelle")
    )
    adjusted_quantity = models.PositiveIntegerField(
        verbose_name=_("Quantité ajustée")
    )
    
    reason = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_("Raison")
    )
    
    class Meta:
        verbose_name = _("Article d'ajustement")
        verbose_name_plural = _("Articles d'ajustement")
        unique_together = ('adjustment', 'product')
    
    def __str__(self):
        return f"{self.product.name} - {self.adjustment.adjustment_number}"
    
    @property
    def quantity_difference(self):
        """Différence de quantité"""
        return self.adjusted_quantity - self.current_quantity
