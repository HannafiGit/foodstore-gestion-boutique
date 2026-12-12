# 📊 Architecture et Flux de Données - Foodstore V2

## 🏗️ Architecture Générale

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENT NAVIGATEUR                         │
│                  (Interface Web HTML/CSS)                    │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              COUCHE PRÉSENTATION                             │
│  ├─ base.html (Navigation & Layout)                         │
│  ├─ dashboard.html (Statistiques & KPIs)                    │
│  ├─ products_* (Produits)                                   │
│  ├─ customers_* (Clients)                                   │
│  ├─ orders_* (Commandes)                                    │
│  ├─ payment_form.html (Paiements)                           │
│  └─ reports.html (Rapports)                                 │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              COUCHE ROUTAGE (Django URLs)                    │
│  ├─ web_urls.py (Routes web)                                │
│  └─ urls.py (Configuration principale)                      │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│          COUCHE MÉTIER (Django Views)                        │
│  ├─ web_views.py (16+ fonctions)                            │
│  │  ├─ dashboard()                                           │
│  │  ├─ product_*() (CRUD produits)                          │
│  │  ├─ customer_*() (CRUD clients)                          │
│  │  ├─ order_*() (CRUD commandes)                           │
│  │  ├─ payment_create()                                     │
│  │  └─ reports()                                             │
│  └─ forms.py (6 formulaires)                                │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│            COUCHE DONNÉES (Django ORM)                       │
│  ├─ models.py (10 modèles interconnectés)                   │
│  │  ├─ Category                                             │
│  │  ├─ Product                                              │
│  │  ├─ Customer                                             │
│  │  ├─ Order                                                │
│  │  ├─ OrderItem                                            │
│  │  ├─ Payment                                              │
│  │  ├─ Invoice                                              │
│  │  ├─ Inventory                                            │
│  │  ├─ StockAdjustment                                      │
│  │  └─ AdjustmentItem                                       │
│  └─ manage.py populate_db (Peuplement de données)           │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│           BASE DE DONNÉES SQLite                             │
│  ├─ store_category (6 enregistrements)                      │
│  ├─ store_product (20 enregistrements)                      │
│  ├─ store_customer (5 enregistrements)                      │
│  ├─ store_order (15 enregistrements)                        │
│  ├─ store_orderitem (N enregistrements)                     │
│  ├─ store_payment (4+ enregistrements)                      │
│  └─ ... (autres tables)                                     │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Flux de Données - Exemple: Créer une Commande

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Utilisateur clique "➕ Ajouter" dans Orders              │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. GET /app/orders/create/                                  │
│    → order_create() view affiche order_form.html            │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. Utilisateur remplit le formulaire:                       │
│    - Sélectionne client                                     │
│    - Ajoute notes (optionnel)                               │
│    - Clique "Enregistrer"                                   │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 4. POST /app/orders/create/                                 │
│    → order_create() valide le formulaire                    │
│    → OrderForm.is_valid()                                   │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 5. Crée une nouvelle Order en base de données               │
│    → Order.objects.create()                                 │
│    → Génère numéro de commande unique                       │
│    → Affecte customer_id                                    │
│    → Status par défaut: 'pending'                           │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 6. Redirige vers détails de la commande                     │
│    → GET /app/orders/{order_id}/                            │
│    → Affiche order_detail.html                              │
│    → Affiche bouton "➕ Ajouter article"                    │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 7. Utilisateur clique "➕ Ajouter article"                  │
│    → GET /app/orders/{id}/add-item/                         │
│    → Affiche order_add_item.html                            │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 8. Utilisateur sélectionne produit, quantité, prix          │
│    → Clique "Ajouter l'article"                             │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 9. POST /app/orders/{id}/add-item/                          │
│    → order_add_item() valide                                │
│    → Crée OrderItem avec:                                   │
│       - order_id                                            │
│       - product_id                                          │
│       - quantity                                            │
│       - unit_price                                          │
│       - total = quantity × unit_price                       │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 10. Order.total se met à jour automatiquement               │
│     (via signal ou propriété)                               │
│     = SUM(OrderItem.total)                                  │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 11. Redirige vers détails de la commande                    │
│     Utilisateur peut:                                       │
│     - Ajouter d'autres articles                             │
│     - Enregistrer un paiement                               │
│     - Voir l'historique                                     │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔄 Flux de Données - Exemple: Enregistrer un Paiement

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Vue détails commande: 💰 Enregistrer paiement            │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. GET /app/payments/create/?order={order_id}               │
│    → payment_create() affiche payment_form.html             │
│    → Affiche montant restant dû                             │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. Utilisateur remplit:                                     │
│    - Montant du paiement                                    │
│    - Méthode (Espèces/Carte/Mobile Money)                   │
│    - Référence (optionnel)                                  │
│    - Notes (optionnel)                                      │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 4. POST /app/payments/create/                               │
│    → payment_create() valide PaymentForm                    │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 5. Crée Payment en base de données:                         │
│    → Payment.objects.create()                               │
│    → Enregistre:                                            │
│       - amount                                              │
│       - method                                              │
│       - payment_date (maintenant)                           │
│       - status = 'completed'                                │
│       - reference                                           │
│       - notes                                               │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 6. Met à jour l'Order automatiquement:                      │
│    → Recalcule amount_paid = SUM(Payment.amount)            │
│    → Recalcule remaining_amount                             │
│    → Met à jour payment_status:                             │
│       Si remaining_amount == 0: 'paid'                      │
│       Si remaining_amount > 0: 'partial' ou 'unpaid'        │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 7. Si complètement payée:                                   │
│    → Peut générer Invoice (facture)                         │
│    → Met à jour loyalité client (points)                    │
│    → Met à jour historique d'inventaire                     │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│ 8. Redirige vers détails de la commande                     │
│    → Affiche le paiement enregistré                         │
│    → Met à jour le statut visuel                            │
│    → Affiche montant restant dû (si applicable)             │
└─────────────────────────────────────────────────────────────┘
```

---

## 📈 Flux de Données - Dashboard

```
┌──────────────────────────────────────────────────────────┐
│ GET /app/ (Dashboard)                                     │
└─────────────────────┬──────────────────────────────────┘
                      │
                      ▼
┌──────────────────────────────────────────────────────────┐
│ dashboard() view récupère les données:                   │
│                                                          │
│ 1. Statistiques d'aujourd'hui:                           │
│    ├─ today_orders = Order.filter(created_at__date=...) │
│    └─ today_revenue = OrderItem.filter(...).aggregate()  │
│                                                          │
│ 2. Statistiques générales:                               │
│    ├─ total_orders = Order.count()                      │
│    ├─ total_revenue = Order.aggregate(Sum('total'))     │
│    ├─ total_products = Product.count()                  │
│    └─ total_customers = Customer.count()                │
│                                                          │
│ 3. Alertes:                                              │
│    ├─ low_stock = Product.filter(quantity<min)          │
│    └─ expiring = Product.filter(expiry_date<7days)      │
│                                                          │
│ 4. Données récentes:                                     │
│    ├─ recent_orders = Order.order_by('-created_at')[:10]│
│    ├─ top_products = OrderItem.aggregate() + sort()     │
│    ├─ loyal_customers = Customer + order count          │
│    └─ payment_methods = Payment.values('method').count()│
│                                                          │
└─────────────────────┬──────────────────────────────────┘
                      │
                      ▼
┌──────────────────────────────────────────────────────────┐
│ Rendu dashboard.html avec context data:                  │
│ - Total: {{ total_orders }}, {{ total_revenue }}, etc.  │
│ - Tables: {% for item in recent_orders %} ...           │
│ - Alertes: {% if low_stock_count > 0 %} Warning ...     │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

---

## 🔍 Requêtes SQL Optimisées

### Exemple 1: customer_detail()
```python
# Récupère le client et ses commandes en 2 requêtes seulement
customer = Customer.objects.prefetch_related(
    'orders__items__product'  # Charge aussi les articles des commandes
).get(id=customer_id)

# Au lieu de:
# 1 requête pour customer
# N requêtes pour chaque order
# N*M requêtes pour chaque order_item
# Économie: (N + N*M - 1) requêtes évitées!
```

### Exemple 2: product_detail()
```python
# Récupère produit et son historique
product = Product.objects.select_related('category').get(id=id)
inventory = product.inventory.all()[:20]  # Dernier 20 mouvements
orders = OrderItem.objects.filter(product=product).select_related(
    'order__customer'
)[:10]  # Dernières 10 commandes
```

---

## 🎯 Interconnexions des Modèles

```
┌──────────────┐
│  Category    │
└────┬─────────┘
     │ 1:N
     │
     ▼
┌──────────────────┐         ┌──────────────┐
│     Product      ├────────►│   Inventory  │
└────┬─────────────┘  1:N    └──────────────┘
     │ 1:N
     │
     ▼
┌──────────────────┐
│   OrderItem      │
└────┬─────────────┘
     │ N:1
     │
     ▼
┌──────────────────┐         ┌──────────────┐
│      Order       ├────────►│   Payment    │
└────┬─────────────┘  1:N    └──────────────┘
     │ N:1
     │
     ▼
┌──────────────┐
│   Customer   │
└──────────────┘
     │
     ├─────────────────┐
     │                 │
     ▼                 ▼
  ┌─────────────┐  ┌────────────┐
  │   Invoice   │  │   Loyalty  │
  └─────────────┘  └────────────┘
```

---

## 💾 Base de Données

### Taille des Données Peuplées
```
┌─────────────────────┬────────┬──────────────┐
│ Tableau             │ Nombre │ Indexé       │
├─────────────────────┼────────┼──────────────┤
│ Category            │    6   │ Oui          │
│ Product             │   20   │ Oui (code)   │
│ Customer            │    5   │ Oui (phone)  │
│ Order               │   15   │ Oui (status) │
│ OrderItem           │  45+   │ Oui          │
│ Payment             │    4   │ Oui (method) │
│ Invoice             │    5   │ Oui          │
│ Inventory           │  100+  │ Oui          │
│ StockAdjustment     │   0    │ Non          │
└─────────────────────┴────────┴──────────────┘
```

---

## 🔐 Flux d'Authentification

```
Requête non authentifiée
        │
        ▼
❌ @login_required décorateur
        │
        ▼
Redirige vers /accounts/login/
        │
        ▼
Utilisateur entre credentials
        │
        ▼
POST /accounts/login/
        │
        ▼
Django auth.authenticate()
        │
        ▼
Création session utilisateur
        │
        ▼
Redirection vers page demandée
        │
        ▼
✅ Page affichée avec user.username
        │
        ▼
Utilisateur peut voir "Mon nom" et se déconnecter
```

---

## 📊 Calculs en Temps Réel - Dashboard

```
Dashboard Chargement (GET /app/)

┌─────────────────────────────────────────────┐
│ QuerySet d'Orders d'aujourd'hui              │
│ Order.objects.filter(                        │
│     created_at__date=today                   │
│ ).count()                                    │
└─────────────────────────────────────────────┘
                │
                ▼ Rendu: {{ today_orders }}
           Affichage: 5

┌─────────────────────────────────────────────┐
│ Revenue d'aujourd'hui (Agrégation)           │
│ OrderItem.objects.filter(                    │
│     order__created_at__date=today            │
│ ).aggregate(                                 │
│     total=Sum(                               │
│         F('quantity') * F('unit_price'),     │
│         output_field=DecimalField()          │
│     )                                        │
│ )                                            │
└─────────────────────────────────────────────┘
                │
                ▼ Rendu: {{ today_revenue }}
           Affichage: 45000 FCFA

┌─────────────────────────────────────────────┐
│ Produits en stock bas                        │
│ Product.objects.filter(                      │
│     quantity__lt=F('min_stock_level')        │
│ ).count()                                    │
└─────────────────────────────────────────────┘
                │
                ▼ Rendu: {{ low_stock_count }}
    Alert Badge: ⚠️ 3 produits
```

---

## 📱 Responsive Design

```
Desktop (≥992px)
┌──────────────────────────────────────────┐
│         NAVBAR (sticky-top)              │
├──────────────┬──────────────────────────┤
│  SIDEBAR     │  MAIN CONTENT            │
│  (fixed)     │  (Dashboard 3 columns)   │
│              │                          │
│  • Dashboard │ [Card] [Card] [Card]    │
│  • Products  │ [Table - 100% width]    │
│  • Customers │                          │
│  • Orders    │                          │
│  • Reports   │                          │
│  • Admin     │                          │
└──────────────┴──────────────────────────┘

Tablet (768px - 991px)
┌────────────────────────────────┐
│        NAVBAR                  │
├────────────────────────────────┤
│  SIDEBAR │ MAIN CONTENT        │
│  (toggle)│ (Dashboard 2 cols)  │
│          │ [Card] [Card]      │
│          │ [Card] [Card]      │
│          │ [Table - 100%]     │
└────────────────────────────────┘

Mobile (<768px)
┌────────────────────────────┐
│        NAVBAR              │
│ (≡ menu - toggleable)      │
├────────────────────────────┤
│  MAIN CONTENT              │
│  (1 colonne)               │
│  [Card - 100%]            │
│  [Card - 100%]            │
│  [Table - scrollable]      │
└────────────────────────────┘
```

---

**Dernière mise à jour**: 29 décembre 2025
**Version**: 2.0
