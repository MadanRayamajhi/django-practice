from django.core.cache import cache


def set_cache(key, value, timeout=300):
    cache.set(key, value, timeout)
    return True


def get_cache(key, default=None):
    return cache.get(key, default)


def delete_cache(key):
    cache.delete(key)


if __name__ == "__main__":
    set_cache("username", "madan")
    print(get_cache("username"))
    delete_cache("username")