from django.core.cache import cache


def get_dashboard_summary():
    key = "dashboard_summary"
    summary = cache.get(key)

    if summary is None:
        summary = {"total_users": 0, "total_orders": 0}
        cache.set(key, summary, timeout=300)

    return summary