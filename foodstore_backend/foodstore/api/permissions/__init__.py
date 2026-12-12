from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """Permet à l'owner de modifier l'objet"""
    
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner == request.user

class IsSalesStaff(permissions.BasePermission):
    """Permet aux vendeurs d'accéder"""
    
    def has_permission(self, request, view):
        return request.user and request.user.groups.filter(name='Sales Staff').exists()

class IsAdminUser(permissions.BasePermission):
    """Permet aux administrateurs d'accéder"""
    
    def has_permission(self, request, view):
        return request.user and request.user.is_staff

class CanManageInventory(permissions.BasePermission):
    """Permission pour gérer l'inventaire"""
    
    def has_permission(self, request, view):
        return request.user and (
            request.user.is_staff or
            request.user.groups.filter(name='Inventory Manager').exists()
        )
