# API Documentation - Foodstore

> Documentation historique : certains exemples ne correspondent pas encore au
> code actuel. En particulier, `/api/v1/auth/login/` est une page de connexion
> par session et non un endpoint de délivrance de token JSON. Vérifiez les
> routes et l'authentification dans le code avant utilisation.

## Authentication

Tous les endpoints (sauf `/auth/`) nécessitent une authentification par token.

### Obtenir un token

```bash
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "your_username", "password": "your_password"}'
```

Réponse:
```json
{
  "token": "YOUR_TOKEN"
}
```

### Utiliser le token

Incluez le token dans les headers de toutes les requêtes:

```bash
curl -X GET http://localhost:8000/api/v1/products/ \
  -H "Authorization: Token YOUR_TOKEN"
```

---

## Endpoints

### 1. PRODUCTS

#### List Products
```bash
GET /api/v1/products/
```

Paramètres de requête:
- `category`: Filtrer par catégorie (ID)
- `is_active`: Filtrer par statut (true/false)
- `search`: Rechercher par code ou nom
- `ordering`: Trier par (name, selling_price, quantity, created_at)
- `page`: Numéro de la page (pagination)

Exemple:
```bash
GET /api/v1/products/?category=123&search=banane&ordering=-selling_price
```

#### Create Product
```bash
POST /api/v1/products/
Content-Type: application/json

{
  "code": "PROD001",
  "name": "Banane",
  "category": "123",
  "purchase_price": 100.00,
  "selling_price": 150.00,
  "discount_price": 130.00,
  "quantity": 100,
  "min_stock_level": 10,
  "unit": "kg",
  "expiry_date": "2025-12-31"
}
```

#### Low Stock Products
```bash
GET /api/v1/products/low_stock/
```

Retourne les produits dont le stock est inférieur au niveau minimum.

#### Expiring Soon
```bash
GET /api/v1/products/expiring_soon/
```

Retourne les produits expirant dans les 7 prochains jours.

#### Add Stock
```bash
POST /api/v1/products/{id}/add_stock/
Content-Type: application/json

{
  "quantity": 50,
  "reference": "PO-001",
  "notes": "Nouvel approvisionnement"
}
```

#### Remove Stock
```bash
POST /api/v1/products/{id}/remove_stock/
Content-Type: application/json

{
  "quantity": 10,
  "movement_type": "adjustment",
  "reference": "ADJ-001",
  "notes": "Ajustement d'inventaire"
}
```

---

### 2. CUSTOMERS

#### List Customers
```bash
GET /api/v1/customers/?search=jean&ordering=-created_at
```

#### Create Customer
```bash
POST /api/v1/customers/
Content-Type: application/json

{
  "first_name": "Client",
  "last_name": "Démo",
  "phone": "0000000001",
  "email": "client@example.com",
  "gender": "M",
  "date_of_birth": "2000-01-01",
  "address": "Adresse fictive",
  "city": "Ville fictive",
  "postal_code": "00000"
}
```

#### Search by Phone
```bash
POST /api/v1/customers/search_by_phone/
Content-Type: application/json

{
  "phone": "0000000001"
}
```

Retourne les détails du client ou 404 si non trouvé.

#### Get Customer Orders
```bash
GET /api/v1/customers/{id}/orders/
```

#### Add Loyalty Points
```bash
POST /api/v1/customers/{id}/add_loyalty_points/
Content-Type: application/json

{
  "points": 50
}
```

---

### 3. ORDERS

#### Create Order
```bash
POST /api/v1/orders/
Content-Type: application/json

{
  "customer": "customer-id",
  "status": "pending",
  "subtotal": 1000.00,
  "discount_amount": 100.00,
  "tax_amount": 110.00,
  "total": 1010.00,
  "items": [
    {
      "product": "product-id",
      "quantity": 2,
      "unit_price": 500.00,
      "discount": 0.00
    }
  ]
}
```

Note: Le numéro de commande est généré automatiquement au format `ORD-YYYYMMDD-0001`

#### Mark as Completed
```bash
POST /api/v1/orders/{id}/mark_as_completed/
```

#### Cancel Order
```bash
POST /api/v1/orders/{id}/cancel/
```

#### Today's Orders
```bash
GET /api/v1/orders/today_orders/
```

#### Order Statistics
```bash
GET /api/v1/orders/statistics/
```

Réponse:
```json
{
  "total_orders": 150,
  "today_orders": 5,
  "completed_orders": 120,
  "pending_orders": 30,
  "total_revenue": "45000.00",
  "today_revenue": "5500.00"
}
```

---

### 4. PAYMENTS

#### Record Payment
```bash
POST /api/v1/payments/
Content-Type: application/json

{
  "order": "order-id",
  "amount": 500.00,
  "method": "cash",
  "status": "completed",
  "reference": "TX-001",
  "notes": "Paiement en espèces"
}
```

Méthodes disponibles:
- `cash` - Espèces
- `card` - Carte bancaire
- `check` - Chèque
- `transfer` - Virement
- `mobile_money` - Mobile Money

#### Daily Payment Summary
```bash
GET /api/v1/payments/daily_summary/
```

Réponse:
```json
[
  {
    "method": "cash",
    "total": "2500.00",
    "count": 5
  },
  {
    "method": "card",
    "total": "3000.00",
    "count": 3
  }
]
```

---

### 5. INVOICES

#### List Invoices
```bash
GET /api/v1/invoices/?status=issued
```

#### Get Invoice Details
```bash
GET /api/v1/invoices/{id}/
```

#### Mark as Paid
```bash
POST /api/v1/invoices/{id}/mark_as_paid/
```

---

### 6. DASHBOARD

#### Dashboard Statistics
```bash
GET /api/v1/store/stats/
```

Réponse complète:
```json
{
  "orders": {
    "total": 150,
    "today": 5
  },
  "revenue": {
    "total": "45000.00",
    "today": "5500.00",
    "last_30_days": "35000.00"
  },
  "products": {
    "total": 250,
    "low_stock": 15,
    "inventory_value": "250000.00"
  },
  "customers": {
    "total": 500,
    "new_today": 2
  },
  "payments": {
    "unpaid_count": 10,
    "unpaid_amount": "5000.00"
  }
}
```

---

## Error Handling

### Common HTTP Status Codes

- `200 OK` - Succès
- `201 Created` - Créé avec succès
- `400 Bad Request` - Données invalides
- `401 Unauthorized` - Non authentifié
- `403 Forbidden` - Pas de permission
- `404 Not Found` - Ressource non trouvée
- `500 Internal Server Error` - Erreur serveur

### Error Response Format

```json
{
  "error": "Description de l'erreur",
  "details": "Détails supplémentaires si applicable"
}
```

---

## Pagination

Les listes sont paginées par défaut avec 20 éléments par page.

Paramètres:
- `page`: Numéro de page

Réponse:
```json
{
  "count": 150,
  "next": "http://localhost:8000/api/v1/products/?page=2",
  "previous": null,
  "results": [...]
}
```

---

## Filtering and Search

### Available Filters

#### Products
- `category` - Par catégorie (ID)
- `is_active` - Par statut actif/inactif
- `unit` - Par unité

#### Orders
- `status` - Par statut
- `payment_status` - Par statut de paiement
- `customer` - Par client (ID)

#### Payments
- `method` - Par méthode
- `status` - Par statut
- `order` - Par commande (ID)

### Search Fields

- Products: `code`, `name`, `description`
- Customers: `first_name`, `last_name`, `phone`, `email`
- Orders: `order_number`

### Ordering

Utilisez le paramètre `ordering`:

```bash
GET /api/v1/products/?ordering=-selling_price  # Descending
GET /api/v1/orders/?ordering=created_at         # Ascending
```

---

## Rate Limiting

Par défaut:
- Utilisateurs anonymes: 100 requêtes/heure
- Utilisateurs authentifiés: 1000 requêtes/heure

---

## Examples

### Exemple 1: Créer une commande complète

```bash
# 1. Chercher un client
curl -X POST http://localhost:8000/api/v1/customers/search_by_phone/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"phone": "0000000001"}'

# 2. Créer la commande
curl -X POST http://localhost:8000/api/v1/orders/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "customer": "customer-uuid",
    "subtotal": 1000,
    "tax_amount": 100,
    "total": 1100,
    "items": [
      {
        "product": "product-uuid",
        "quantity": 2,
        "unit_price": 500
      }
    ]
  }'

# 3. Enregistrer le paiement
curl -X POST http://localhost:8000/api/v1/payments/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "order": "order-uuid",
    "amount": 1100,
    "method": "cash",
    "status": "completed"
  }'
```

---

Pour plus d'informations, consultez la documentation complète ou contactez l'équipe de support.
