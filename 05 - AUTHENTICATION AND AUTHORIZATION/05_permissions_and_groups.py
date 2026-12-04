from django.contrib.auth.models import Group, Permission
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.contenttypes.models import ContentType
from django.http import HttpResponse


def create_product_manager_group(Product):
    group, _ = Group.objects.get_or_create(
        name="Product Managers"
    )

    content_type = ContentType.objects.get_for_model(Product)

    permissions = Permission.objects.filter(
        content_type=content_type,
        codename__in=[
            "add_product",
            "change_product",
            "view_product",
        ],
    )

    group.permissions.add(*permissions)
    return group


@login_required
@permission_required("store.view_product", raise_exception=True)
def product_permission_practice(request):
    return HttpResponse("Product viewing permission granted.")