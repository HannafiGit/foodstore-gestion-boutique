# Foodstore Backend - Django REST API

## Description
Backend Django pour une application de gestion de boutique alimentaire avec support pour :
- Gestion des produits et catégories
- Gestion des clients et commandes
- Système de facturation et paiement
- Gestion d'inventaire
- Application mobile Flutter
- Système POS pour scanner et facturation

## Installation

### Prérequis
- Python 3.8+
- PostgreSQL (optionnel, SQLite par défaut)
- Redis (pour Celery)
- virtualenv

### Étapes d'installation

1. **Créer un environnement virtuel**
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Configurer les variables d'environnement**
```bash
cp .env.example .env
# Éditer le fichier .env avec vos paramètres
```

4. **Initialiser la base de données**
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic
```

5. **Démarrer le serveur**
```bash
python manage.py runserver
```

6. **Démarrer Celery (optionnel, pour les tâches asynchrones)**
```bash
celery -A foodstore worker -l info
celery -A foodstore beat -l info
```

## Structure du projet

```
foodstore_backend/
├── foodstore/                 # Dossier principal du projet
│   ├── store/                # Application de gestion de boutique
│   │   ├── models.py         # Modèles de base de données
│   │   ├── admin.py          # Configuration Django Admin
│   │   ├── tasks.py          # Tâches Celery
│   │   ├── signals.py        # Signaux Django
│   │   ├── urls.py           # URLs de l'app
│   │   └── views.py          # Vues
│   │
│   ├── api/                  # API REST
│   │   ├── serializers/      # Sérialiseurs DRF
│   │   ├── views/            # ViewSets DRF
│   │   └── permissions/      # Permissions personnalisées
│   │
│   ├── settings.py           # Configuration Django
│   ├── urls.py              # URLs principales
│   ├── wsgi.py              # WSGI
│   ├── asgi.py              # ASGI
│   └── celery.py            # Configuration Celery
│
├── templates/               # Templates HTML
├── static/                  # Fichiers statiques
├── media/                   # Fichiers médias
├── logs/                    # Fichiers journaux
├── manage.py               # Commandes Django
└── requirements.txt        # Dépendances Python
```

## Modèles de données

### Category
Catégories de produits

### Product
Produits alimentaires avec:
- Code-barres/SKU
- Pricing (prix d'achat, prix de vente, prix réduit)
- Gestion d'inventaire
- Dates d'expiration
- Marge bénéficiaire

### Customer
Clients avec:
- Informations personnelles
- Adresse
- Système de points de fidélité
- Historique d'achats

### Order
Commandes avec:
- Numéro unique
- Statut (en attente, confirmée, complétée, annulée)
- Statut de paiement
- Calcul automatique des totaux
- Articles de commande

### Invoice
Factures liées aux commandes

### Payment
Paiements avec support de plusieurs méthodes:
- Espèces
- Carte bancaire
- Chèque
- Virement
- Mobile Money

### Inventory
Historique complet des mouvements de stock

### StockAdjustment
Ajustements de stock avec approbation

## API Endpoints

### Catégories
- `GET /api/v1/categories/` - Liste les catégories
- `POST /api/v1/categories/` - Crée une catégorie
- `GET /api/v1/categories/{id}/` - Détails d'une catégorie
- `PUT /api/v1/categories/{id}/` - Met à jour une catégorie
- `DELETE /api/v1/categories/{id}/` - Supprime une catégorie
- `GET /api/v1/categories/active_categories/` - Catégories actives

### Produits
- `GET /api/v1/products/` - Liste les produits
- `POST /api/v1/products/` - Crée un produit
- `GET /api/v1/products/{id}/` - Détails d'un produit
- `PUT /api/v1/products/{id}/` - Met à jour un produit
- `DELETE /api/v1/products/{id}/` - Supprime un produit
- `GET /api/v1/products/low_stock/` - Produits en stock bas
- `GET /api/v1/products/expiring_soon/` - Produits expirant bientôt
- `POST /api/v1/products/{id}/add_stock/` - Ajoute du stock
- `POST /api/v1/products/{id}/remove_stock/` - Réduit le stock
- `GET /api/v1/products/statistics/` - Statistiques

### Clients
- `GET /api/v1/customers/` - Liste les clients
- `POST /api/v1/customers/` - Crée un client
- `GET /api/v1/customers/{id}/` - Détails d'un client
- `PUT /api/v1/customers/{id}/` - Met à jour un client
- `DELETE /api/v1/customers/{id}/` - Supprime un client
- `POST /api/v1/customers/search_by_phone/` - Recherche par téléphone
- `GET /api/v1/customers/{id}/orders/` - Commandes du client
- `POST /api/v1/customers/{id}/add_loyalty_points/` - Ajoute des points

### Commandes
- `GET /api/v1/orders/` - Liste les commandes
- `POST /api/v1/orders/` - Crée une commande
- `GET /api/v1/orders/{id}/` - Détails d'une commande
- `PUT /api/v1/orders/{id}/` - Met à jour une commande
- `DELETE /api/v1/orders/{id}/` - Supprime une commande
- `POST /api/v1/orders/{id}/mark_as_completed/` - Marque comme complétée
- `POST /api/v1/orders/{id}/cancel/` - Annule la commande
- `GET /api/v1/orders/today_orders/` - Commandes du jour
- `GET /api/v1/orders/statistics/` - Statistiques

### Factures
- `GET /api/v1/invoices/` - Liste les factures
- `GET /api/v1/invoices/{id}/` - Détails d'une facture
- `POST /api/v1/invoices/{id}/mark_as_paid/` - Marque comme payée

### Paiements
- `GET /api/v1/payments/` - Liste les paiements
- `POST /api/v1/payments/` - Crée un paiement
- `GET /api/v1/payments/daily_summary/` - Résumé du jour

### Dashboard
- `GET /api/v1/store/stats/` - Statistiques du tableau de bord

## Authentification

L'API utilise Token Authentication. Incluez le token dans les headers:
```
Authorization: Token <your-token>
```

## Configuration

### Variables d'environnement importantes

```
DEBUG=True                          # Mode debug
SECRET_KEY=your-secret-key         # Clé secrète Django
ALLOWED_HOSTS=localhost,127.0.0.1  # Hosts autorisés

# Database
DB_ENGINE=django.db.backends.postgresql
DB_NAME=foodstore_db
DB_USER=foodstore_user
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

# Redis
REDIS_URL=redis://localhost:6379/0

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000

# Email
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

## Admin Django

Accédez à l'interface d'administration :
- URL: http://localhost:8000/admin/
- Créez un compte superutilisateur avec `python manage.py createsuperuser`

## Déploiement

Pour la production, voir les paramètres dans `settings.py` :
- Utiliser PostgreSQL
- Configurer les variables d'environnement
- Utiliser Gunicorn comme serveur WSGI
- Mettre en place un reverse proxy (Nginx)
- Activer HTTPS

## License

MIT License
