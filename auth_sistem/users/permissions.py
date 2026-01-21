from rest_framework import permissions
from .models import AuthToken


class IsAuthenticatedCustom(permissions.BasePermission):
    def has_permission(self, request, view):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return False
        
        if not auth_header.startswith('Token '):
            return False
        
        token_key = auth_header.replace('Token ', '')
        try:
            token = AuthToken.objects.get(key=token_key)
            if not token.user.is_active:
                return False
            
            request.user = token.user
            return True
        except AuthToken.DoesNotExist:
            return False