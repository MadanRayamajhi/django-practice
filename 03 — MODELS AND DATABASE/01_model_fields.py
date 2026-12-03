# Django Model Fields Practice

# models.py मा प्रयोग हुने उदाहरण:
#
# from django.db import models
#
# class Product(models.Model):
#     name = models.CharField(max_length=100)
#     description = models.TextField(blank=True)
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     stock = models.PositiveIntegerField(default=0)
#     is_active = models.BooleanField(default=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#
#     def __str__(self):
#         return self.name

model_fields = {
    "name": "CharField",
    "description": "TextField",
    "price": "DecimalField",
    "stock": "PositiveIntegerField",
    "is_active": "BooleanField",
    "created_at": "DateTimeField",
}

for field, field_type in model_fields.items():
    print(f"{field}: {field_type}")