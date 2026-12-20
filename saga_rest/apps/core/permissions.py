from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsSuperUser(BasePermission):
    """ 
    Solo superusuarios pueden acced
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_superuser
    
class HasAnyPermission(BasePermission):
    """ 
    Permiso para que pasi si el usuario tiene AL MENOS UNO de los permisos
    listados en 'required_permissions' de la vista.
    
    Los superusuarios pasan siempre.
    """
    def has_permission(self, request, view):
        user = request.user
        if not (user and user.is_authenticated):
            return False
        if user.is_superuser:
            return True
        required = getattr(view, "required_permissions", None)
        if not required:
            return True
        return any(user.has_perm(p) for p in required)