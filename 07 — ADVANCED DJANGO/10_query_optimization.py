from store.models import Product


def get_optimized_products():
    return (
        Product.objects
        .select_related("category")
        .prefetch_related("reviews")
        .only(
            "id",
            "name",
            "price",
            "category__id",
            "category__name",
        )
    )