# Django Delete Records Practice

# from store.models import Product
#
# Delete one record:
# product = Product.objects.get(pk=1)
# product.delete()
#
# Delete matching records:
# Product.objects.filter(stock=0).delete()
#
# Check before deleting:
# product = Product.objects.filter(pk=1).first()
#
# if product is not None:
#     product.delete()
#
# IMPORTANT:
# delete() permanently removes records from the database
# unless your application has a separate recovery mechanism.
#
# Always verify the filter before bulk deletion.

deletion_steps = [
    "Identify the target record",
    "Verify the record or filter",
    "Delete only the intended records",
    "Check the result",
]

for step in deletion_steps:
    print("Deletion step:", step)