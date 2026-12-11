import asyncio
from django.http import JsonResponse


async def async_status_view(request):
    await asyncio.sleep(1)

    return JsonResponse({
        "status": "success",
        "message": "Async Django view executed successfully."
    })