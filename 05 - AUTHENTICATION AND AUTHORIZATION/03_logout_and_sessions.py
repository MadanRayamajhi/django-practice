from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import redirect
from django.views.decorators.http import require_POST


@login_required
@require_POST
def user_logout(request):
    logout(request)
    return redirect("login")


@login_required
def session_practice(request):
    visits = request.session.get("visits", 0) + 1
    request.session["visits"] = visits

    return HttpResponse(
        f"Welcome {request.user.username}. Session visits: {visits}"
    )