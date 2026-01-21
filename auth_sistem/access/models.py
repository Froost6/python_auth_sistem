from django.db import models
from django.conf import settings

class Role(models.Model):
    name = models.CharField(max_length=255, unique=True)
    desc = models.TextField(blank=True)

    def __str__(self):
        return self.name
    
class Permission(models.Model):
    code = models.CharField(max_length=255, unique=True)
    desk = models.TextField(blank=True)

    def __str__(self):
        return self.code
    

class RolePermissions(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('role','permission')

class UserRole(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'role')
