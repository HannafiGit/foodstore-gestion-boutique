# Foodstore — gestion de boutique alimentaire

Foodstore est un projet de gestion de boutique alimentaire. Il comprend une
application web et une API construites avec Django et Django REST Framework.
L'objectif est de centraliser le suivi des produits, des clients, des commandes
et des paiements.

## État du projet

- **Backend et interface web :** modèles, administration Django, pages de gestion,
  tableau de bord et API REST sont présents dans le projet.
- **Tests :** des tests existent pour plusieurs modèles et une vue web ; ils ne
  couvrent pas encore toutes les fonctionnalités.
- **Mobile :** `foodstore_mobile/` contient des documents de préparation. Une
  application Flutter fonctionnelle reste à développer.
- **Statut :** projet en développement, non prêt pour une mise en production.
  Les anciennes documentations peuvent décrire des fonctions prévues ou non
  vérifiées ; le code fait référence.

## Fonctionnalités présentes

- Catalogue de produits et catégories, quantités et alertes de stock.
- Fiches clients, commandes, articles et paiements.
- Tableau de bord et pages de consultation des rapports.
- API REST pour les catégories, produits, clients, commandes, factures et
  paiements.

Certaines fonctions nécessitent encore des vérifications et des tests avant un
usage réel.

## Technologies

Python, Django, Django REST Framework, SQLite ou PostgreSQL, Celery et Redis.
L'interface web utilise Bootstrap. Flutter est envisagé pour le mobile.

## Aperçu

Les captures utilisent uniquement des données fictives.

![Tableau de bord Foodstore](captures/tableau-de-bord.png)

![Liste des produits Foodstore](captures/produits.png)

Un [court diaporama vidéo](captures/apercu-foodstore.mp4) présente ces deux
captures ; il ne s'agit pas d'une démonstration interactive.

## Démarrage local sous Windows

Depuis la racine du projet, dans PowerShell :

```powershell
cd foodstore_backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Sans fichier `.env`, les paramètres par défaut utilisent SQLite localement.
L'exemple `foodstore_backend/.env.example` configure PostgreSQL : ne le copiez
que si vous avez adapté les paramètres de votre base. Redis et Celery ne sont
nécessaires que pour les tâches asynchrones.

Après connexion avec le compte créé :

- Interface web : <http://127.0.0.1:8000/app/>
- Administration : <http://127.0.0.1:8000/admin/>
- API navigable : <http://127.0.0.1:8000/api/v1/>

La configuration par défaut est destinée au développement. Ne pas exposer le
serveur sur Internet sans revoir les secrets, les permissions et les paramètres
de sécurité. Pour un accès depuis le réseau local, configurez explicitement
`ALLOWED_HOSTS` et, si nécessaire, `CORS_ALLOWED_ORIGINS` dans votre environnement.

## Tests

Depuis `foodstore_backend/`, dans l'environnement virtuel :

```powershell
python -m pytest -o addopts="" -q
```

Cette commande évite l'option de couverture configurée dans `pytest.ini`, qui
nécessite un greffon supplémentaire.

## Organisation

```text
foodstore_backend/  Backend Django, interface web et tests
foodstore_mobile/   Notes pour une future application mobile
```

## Licence

Aucune licence n'est actuellement fournie avec le projet.
