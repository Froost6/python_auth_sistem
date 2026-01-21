from rest_framework.permissions import BasePermission
from access.models import UserRole, RolePermissions

class HasPermissions(BasePermission):

    def has_permission(self, request, view):
        required_permission = getattr(view, 'required_permission', None)
        if not required_permission:
            return True

        user = getattr(request, 'user', None)
        if not user:
            return False

        role_ids = UserRole.objects.filter(user=user).values_list('role_id', flat=True)

        permissions = RolePermissions.objects.filter(role_id__in=role_ids).values_list('permission__code', flat=True)

        return required_permission in permissions
