# Guide d'Utilisation de l'Interface Web Foodstore

## 🚀 Accès à l'Application

### URL de l'Application
```
http://localhost:8000/app/
```

### Identifiants de Connexion
Utilisez le compte créé localement avec `python manage.py createsuperuser`.

---

## 📊 Tableau de Bord (Dashboard)

Après connexion, vous accédez au **tableau de bord** qui affiche:

### 🎯 Statistiques Clés
- **Commandes totales** : Nombre total de commandes
- **Commandes d'aujourd'hui** : Commandes du jour en cours
- **Produits actifs** : Nombre de produits disponibles
- **Clients** : Nombre total de clients enregistrés

### 💰 Chiffre d'Affaires
- **Aujourd'hui** : Revenue du jour actuel
- **30 derniers jours** : Revenue des 30 derniers jours
- **Total** : Revenue cumulée

### ⚠️ Alertes
- **Stock bas** : Produits dont le stock est inférieur au minimum
- **Produits expirant** : Produits dont l'expiration est dans 7 jours

### 📋 Données Récentes
- **Dernières commandes** : Tableau avec les 10 dernières commandes
- **Meilleurs produits** : Top 5 produits les plus vendus
- **Clients fidèles** : Top 5 clients avec leurs points de fidélité
- **Paiements par méthode** : Résumé des paiements

---

## 🛒 Gestion des Produits

### Accéder à la Liste
**Menu latéral** → **Produits** ou `/app/products/`

### Actions Disponibles

#### 👁️ Consulter un Produit
1. Cliquez sur le bouton **👁️** (Voir)
2. Consultez les détails:
   - Informations (code, catégorie, unité)
   - Tarification (prix d'achat, vente, remise, marge)
   - Stock (quantité, niveau minimum, état)
   - **Historique d'inventaire** (20 derniers mouvements)
   - **Commandes incluant ce produit** (10 dernières)

#### ✏️ Modifier un Produit
1. Cliquez sur le bouton **✏️** (Modifier)
2. Modifiez les champs souhaités
3. Cliquez sur **Enregistrer**

#### ➕ Créer un Produit
1. Cliquez sur **➕ Ajouter** (en haut à droite)
2. Remplissez le formulaire:
   - **Informations**: Code, nom, catégorie, unité, description
   - **Tarification**: Prix d'achat, vente, remise éventuelle
   - **Inventaire**: Quantité, niveau minimum, date d'expiration
   - **Fichier**: Image du produit
   - **Paramètres**: Actif/Inactif
3. Cliquez sur **Enregistrer**

#### 🔍 Rechercher
Utilisez la barre de recherche:
- Tapez un nom de produit
- Sélectionnez une catégorie
- Cliquez sur **Chercher**

---

## 👥 Gestion des Clients

### Accéder à la Liste
**Menu latéral** → **Clients** ou `/app/customers/`

### Actions Disponibles

#### 👁️ Consulter un Client
1. Cliquez sur le bouton **👁️** (Voir)
2. Consultez:
   - **Informations personnelles**: Nom, email, téléphone, adresse
   - **Statistiques**: Nombre de commandes, montant dépensé, points fidélité
   - **Historique des commandes**: Toutes les commandes du client
3. Cliquez sur **Nouvelle commande** pour créer une commande rapide

#### ✏️ Modifier un Client
1. Cliquez sur le bouton **✏️** (Modifier)
2. Modifiez les informations
3. Cliquez sur **Enregistrer**

#### ➕ Créer un Client
1. Cliquez sur **➕ Ajouter**
2. Remplissez le formulaire:
   - **Informations personnelles**: Prénom, nom, email, téléphone
   - **Adresse**: Rue, code postal, ville
   - **Fidélité**: Points initiaux
   - **Paramètres**: Actif/Inactif
3. Cliquez sur **Enregistrer**

---

## 🛍️ Gestion des Commandes

### Accéder à la Liste
**Menu latéral** → **Commandes** ou `/app/orders/`

### Actions Disponibles

#### 📊 Filtrer les Commandes
1. Entrez un numéro de commande ou un nom de client
2. Sélectionnez un statut (En attente, Confirmée, Complétée, Annulée)
3. Sélectionnez un statut de paiement (Payée, Partiellement, Non payée)
4. Cliquez sur **Filtrer**

#### 👁️ Consulter une Commande
1. Cliquez sur le bouton **👁️** (Voir)
2. Consultez:
   - **Informations**: N°, client, date, notes
   - **Statuts**: Statut de la commande et du paiement
   - **Articles**: Détail de tous les produits commandés
   - **Paiements**: Historique des paiements et montant restant dû
3. Boutons d'action:
   - **➕ Ajouter article**: Ajouter d'autres produits
   - **💰 Enregistrer paiement**: Enregistrer un paiement

#### ➕ Créer une Commande
1. Cliquez sur **➕ Ajouter**
2. Sélectionnez le client
3. Ajoutez des notes si nécessaire
4. Cliquez sur **Enregistrer**
5. Vous serez redirigé vers la commande où vous pourrez:
   - **Ajouter des articles** via le bouton **➕ Ajouter article**
   - **Enregistrer des paiements** via le bouton **💰 Enregistrer paiement**

#### 📦 Ajouter des Articles
1. Cliquez sur **➕ Ajouter article** dans la commande
2. Sélectionnez le produit
3. Entrez la quantité et le prix unitaire
4. Cliquez sur **Ajouter l'article**
5. Le total de la commande se met à jour automatiquement

---

## 💰 Enregistrer un Paiement

### Procédure
1. Dans la page de commande, cliquez sur **💰 Enregistrer paiement**
2. Remplissez les champs:
   - **Montant**: Montant du paiement (max: montant restant dû)
   - **Méthode**: Espèces (💵), Carte (💳), ou Mobile Money (📱)
   - **Référence**: Optionnel - numéro de transaction, chèque, etc.
   - **Notes**: Observations éventuelles
3. Cliquez sur **Enregistrer paiement**
4. Le statut de la commande se met à jour automatiquement:
   - Si complètement payée: **Payée** ✓
   - Si partiellement payée: **Partiellement payée** ⚠️
   - Si non payée: **Non payée** ✗

---

## 📈 Rapports et Analyses

### Accéder aux Rapports
**Menu latéral** → **Rapports** ou `/app/reports/`

### Données Disponibles

#### 🎯 KPIs Principaux
- Nombre de commandes
- Chiffre d'affaires total
- Nombre de clients
- Panier moyen

#### 📊 Ventes par Catégorie
- Tableau montrant:
  - Nombre d'articles vendus par catégorie
  - Chiffre d'affaires par catégorie
  - Pourcentage du total

#### ⭐ Top 10 Produits
- Tableau avec:
  - Produits les plus vendus
  - Quantités vendues
  - Chiffre d'affaires généré

#### 💳 Paiements
- **Par méthode**: Répartition entre Espèces, Carte, Mobile Money
- **Par statut**: Payées, Partiellement payées, Non payées

#### 📋 Statuts des Commandes
- Distribution des commandes par statut
- Pourcentages de chaque statut

### Filtrer par Période
1. Sélectionnez une date de début
2. Sélectionnez une date de fin
3. Cliquez sur **Filtrer**
4. Cliquez sur **Réinitialiser** pour revenir à la période par défaut

---

## 🔐 Sécurité et Authentification

### Connexion
1. Accédez à `/accounts/login/`
2. Entrez vos identifiants
3. Cliquez sur **Connexion**

### Déconnexion
- Cliquez sur votre nom en haut à droite
- Cliquez sur **Déconnexion**

---

## 🎨 Navigation

### Barre de Navigation (Haut)
- **Logo Foodstore** 🛒: Retour au tableau de bord
- **Menu utilisateur** (haut droit):
  - Affiche votre nom et statut
  - Permet de se déconnecter

### Barre Latérale (Gauche)
- **Dashboard**: Tableau de bord
- **Products**: Gestion des produits
- **Customers**: Gestion des clients
- **Orders**: Gestion des commandes
- **Reports**: Rapports et analyses
- **Administration**: Panneau d'administration Django

---

## 📱 Interface Responsive

L'interface est entièrement responsive et fonctionne sur:
- 💻 Ordinateurs de bureau
- 📱 Tablettes
- 📲 Téléphones mobiles

---

## 💡 Conseils Pratiques

### Gestion du Stock
- Vérifiez régulièrement les alertes de **stock bas**
- Ajustez le niveau minimum des produits selon vos besoins

### Points de Fidélité
- Les points sont attribués automatiquement lors de la création des commandes
- Consultez le profil client pour voir les points accumulés

### Historique des Inventaire
- Chaque modification de stock est enregistrée
- Consultez l'historique pour tracer tous les mouvements

### Rapports
- Utilisez les rapports pour analyser les tendances de vente
- Identifiez les produits populaires et les heures creuses

---

## 🆘 Dépannage

### Problème: Les données ne s'affichent pas
**Solution**: Assurez-vous que les migrations sont appliquées et les données peuplées
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py populate_db
```

### Problème: Le serveur ne démarre pas
**Solution**: Vérifiez que le port 8000 n'est pas utilisé
```bash
python manage.py runserver 8000
```

### Problème: Les images ne s'affichent pas
**Solution**: Assurez-vous que les fichiers statiques sont correctement configurés

---

## 📞 Support

Pour toute question ou problème technique, consultez les logs du serveur Django ou contactez votre administrateur.

---

**Dernière mise à jour**: 29 décembre 2025
**Version**: 2.0 - Interface Web complète avec tableau de bord, gestion des produits/clients/commandes et rapports
