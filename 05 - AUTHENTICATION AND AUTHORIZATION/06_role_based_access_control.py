from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse


@login_required
def role_based_dashboard(request):
    user = request.user

    if user.is_superuser:
        return HttpResponse("Admin Dashboard")

    if user.groups.filter(name="Organizers").exists():
        return HttpResponse("Organizer Dashboard")

    if user.groups.filter(name="Customers").exists():
        return HttpResponse("Customer Dashboard")

    raise PermissionDenied("No role assigned to this user.")