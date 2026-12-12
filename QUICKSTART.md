## 🚀 DÉMARRAGE RAPIDE - Foodstore

### ⚙️ Installation du Backend Django

#### 1️⃣ Préparation
```bash
cd foodstore_backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

#### 2️⃣ Installation des dépendances
```bash
pip install -r requirements.txt
```

#### 3️⃣ Configuration
```bash
cp .env.example .env
# Modifiez le fichier .env si nécessaire
```

#### 4️⃣ Base de données
```bash
python manage.py migrate
python manage.py createsuperuser  # Créer un compte admin
```

#### 5️⃣ Démarrage du serveur
```bash
python manage.py runserver
```

✅ **Le serveur tourne sur** `http://localhost:8000`

---

### 🔐 Accès Admin Django

**URL**: http://localhost:8000/admin/

Utilisez les identifiants créés avec `createsuperuser`

**Depuis l'admin Django vous pouvez:**
- ✅ Ajouter/modifier des catégories
- ✅ Gérer les produits
- ✅ Gérer les clients
- ✅ Suivre les commandes
- ✅ Gérer les factures et paiements
- ✅ Visualiser l'historique d'inventaire

---

### 📱 API REST

**Base URL**: `http://localhost:8000/api/v1/`

#### Endpoints principaux

```
# Produits
GET    /api/v1/products/
POST   /api/v1/products/
GET    /api/v1/products/low_stock/
GET    /api/v1/products/expiring_soon/

# Clients
GET    /api/v1/customers/
POST   /api/v1/customers/
POST   /api/v1/customers/search_by_phone/

# Commandes
GET    /api/v1/orders/
POST   /api/v1/orders/
GET    /api/v1/orders/today_orders/
GET    /api/v1/orders/statistics/

# Paiements
GET    /api/v1/payments/
POST   /api/v1/payments/
GET    /api/v1/payments/daily_summary/

# Dashboard
GET    /api/v1/store/stats/
```

**Documentation complète**: Voir [API_DOCUMENTATION.md](API_DOCUMENTATION.md)

---

### 🗂️ Structure créée

```
Mon projet/
├── foodstore_backend/         ✅ Backend Django complet
│   ├── foodstore/
│   │   ├── store/            - App de gestion de boutique
│   │   ├── api/              - API REST avec serializers & views
│   │   ├── settings.py       - Configuration Django
│   │   ├── urls.py           - URLs de l'application
│   │   └── celery.py         - Tâches asynchrones
│   ├── requirements.txt       - Dépendances Python
│   ├── manage.py            - Commandes Django
│   ├── Dockerfile           - Configuration Docker
│   └── docker-compose.yml   - Orchestration services
│
├── foodstore_mobile/          ⚠️ À développer (Structure prête)
│   ├── README.md
│   └── STRUCTURE.md
│
├── README.md                  - Documentation du projet
├── API_DOCUMENTATION.md       - Guide API complet
├── CHANGELOG.md              - Historique des versions
└── CONTRIBUTING.md           - Guide de contribution
```

---

### 📊 Modèles de base de données

**Créés et prêts à l'emploi:**

- **Category** - Catégories de produits
- **Product** - Produits alimentaires avec prix, stock, expiration
- **Customer** - Clients avec points de fidélité
- **Order & OrderItem** - Commandes et articles
- **Invoice** - Factures
- **Payment** - Paiements (multiple méthodes)
- **Inventory** - Historique de mouvements
- **StockAdjustment** - Ajustements avec workflow

---

### 🔧 Fonctionnalités implémentées

#### ✅ Gestion des produits
- Code-barres/SKU unique
- Multi-catégories
- Suivi du stock intelligent
- Détection de stock bas automatique
- Gestion des dates d'expiration
- Calcul de marges bénéficiaires

#### ✅ Gestion des clients
- Profils complets
- Historique d'achats
- Points de fidélité
- Recherche par téléphone

#### ✅ Gestion des commandes
- Numérotation automatique
- Statuts de commande
- Calcul automatique des totaux
- Panier avec articles

#### ✅ Facturation & Paiement
- Factures générées automatiquement
- 5 méthodes de paiement
- Paiements partiels supportés
- Suivi du statut

#### ✅ Inventaire
- Historique complet des mouvements
- 5 types de mouvement
- Ajustements avec approbation
- Alertes automatiques

#### ✅ Admin Django
- Interface riche et intuitive
- Recherche et filtrage avancés
- Actions groupées
- Tableaux colorisés

#### ✅ API REST
- Token authentication
- Pagination
- Filtrage et recherche
- Endpoints CRUD complets
- Tâches asynchrones avec Celery

---

### 🐳 Déploiement avec Docker (Optionnel)

```bash
cd foodstore_backend

# Démarrer tous les services
docker-compose up -d

# Services lancés:
# - PostgreSQL (http://localhost:5432)
# - Redis (http://localhost:6379)
# - Django Web (http://localhost:8000)
# - Celery Worker
# - Celery Beat
```

---

### 📝 Prochaines étapes

1. **Tester l'API** 
   - Voir [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
   - Utiliser Postman ou cURL

2. **Ajouter des données**
   - Via l'admin Django
   - Via les API endpoints

3. **Développer l'app Flutter** (Phase 2)
   - Structure prête dans `foodstore_mobile/`
   - Intégration API avec le backend

4. **Système POS** (Phase 3)
   - Scanner code-barres
   - Facturation rapide
   - Reçus

---

### 📞 Besoin d'aide?

- Consultez [README.md](README.md) pour la documentation complète
- Lisez [API_DOCUMENTATION.md](API_DOCUMENTATION.md) pour les endpoints
- Voir [CONTRIBUTING.md](CONTRIBUTING.md) pour contribuer

---

### ✨ Points clés

✅ **Base de données professionnelle** avec tous les modèles essentiels
✅ **API REST complète** avec authentification
✅ **Admin Django riche** avec interface intuitive
✅ **Structure scalable** pour la croissance
✅ **Documentation complète** (README, API, CHANGELOG)
✅ **Docker ready** pour déploiement facile
✅ **Tests** framework inclus
✅ **Tâches asynchrones** avec Celery

---

**Bon développement! 🚀**

Créé avec ❤️ pour votre boutique alimentaire.
