#!/bin/bash

# Script de démarrage du projet Foodstore

echo "==================================="
echo "  Foodstore - Setup Automatique    "
echo "==================================="
echo ""

# Aller dans le dossier backend
cd foodstore_backend

echo "📦 Installation des dépendances Python..."
python -m venv venv

# Activation du virtualenv
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

echo "📥 Installation des packages..."
pip install -r requirements.txt

echo "🗄️  Configuration de la base de données..."
cp .env.example .env

echo "🔄 Migrations..."
python manage.py migrate

echo ""
echo "==================================="
echo "  Configuration complète! ✅       "
echo "==================================="
echo ""
echo "Prochaines étapes:"
echo "1. Éditer le fichier .env avec vos paramètres"
echo "2. Créer un superutilisateur:"
echo "   python manage.py createsuperuser"
echo "3. Démarrer le serveur:"
echo "   python manage.py runserver"
echo "4. Accès Admin:"
echo "   http://localhost:8000/admin/"
echo ""
