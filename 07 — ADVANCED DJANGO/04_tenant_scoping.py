from django.core.exceptions import PermissionDenied

from store.models import Product


def get_tenant_products(user, tenant_id):
    if not user.is_authenticated:
        raise PermissionDenied("Authentication is required.")

    if not user.is_staff and not hasattr(user, "tenant_id"):
        raise PermissionDenied("User is not assigned to a tenant.")

    if not user.is_staff and user.tenant_id != tenant_id:
        raise PermissionDenied("Access to this tenant is denied.")

    return Product.objects.filter(tenant_id=tenant_id)