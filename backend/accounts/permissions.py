from rest_framework import permissions
from .models import TenantMembership


class IsTenantMember(permissions.BasePermission):
    """Allows access only to active members of the tenant specified by X-Tenant-Slug header or query param."""

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        tenant_slug = request.headers.get("X-Tenant-Slug") or request.query_params.get("tenant")
        if not tenant_slug:
            return False
        return TenantMembership.objects.filter(
            user=request.user,
            tenant__slug=tenant_slug,
            tenant__is_active=True,
            is_active=True,
        ).exists()