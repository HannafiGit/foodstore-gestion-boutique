"""
Middleware pour forcer l'authentification
"""
from django.shortcuts import redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required


class LoginRequiredMiddleware:
    """Middleware qui redirige vers la connexion si l'utilisateur n'est pas authentifié"""
    
    def __init__(self, get_response):
        self.get_response = get_response
        # URLs publiques (accessible sans connexion)
        self.public_urls = [
            '/admin/',  # Admin Django
            '/accounts/login/',  # Page de login
            '/accounts/logout/',  # Logout
            '/api/v1/auth/login/',  # API login
            '/static/',  # Fichiers statiques
            '/media/',  # Fichiers médias
        ]
    
    def __call__(self, request):
        # Vérifier si l'URL est publique
        path = request.path
        is_public = any(path.startswith(url) for url in self.public_urls)
        
        # Si l'URL n'est pas publique ET l'utilisateur n'est pas authentifié
        if not is_public and not request.user.is_authenticated:
            return redirect(reverse('login'))
        
        response = self.get_response(request)
        return response
