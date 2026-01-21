from django.contrib import admin
from .models import Role, Permission, RolePermissions, UserRole

class RolePermissionsInline(admin.TabularInline):
    model = RolePermissions
    extra = 1

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('name',)
    inlines = [RolePermissionsInline]

@admin.register(Permission)
class PermissionsAdmin(admin.ModelAdmin):
    list_display = ('code',)

@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')

@admin.register(RolePermissions)
class RolePermissionsAdmin(admin.ModelAdmin):
    list_display = ('role', 'permission')
