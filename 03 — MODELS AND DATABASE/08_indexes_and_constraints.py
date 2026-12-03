# Django Database Indexes and Constraints Practice

# from django.db import models
#
# class Customer(models.Model):
#     email = models.EmailField(unique=True)
#     age = models.PositiveIntegerField()
#     is_active = models.BooleanField(default=True)
#
#     class Meta:
#         indexes = [
#             models.Index(fields=["is_active"]),
#         ]
#         constraints = [
#             models.CheckConstraint(
#                 condition=models.Q(age__gte=18),
#                 name="customer_age_at_least_18",
#             ),
#         ]
#
# An index can improve certain queries, but it uses storage
# and can make writes more expensive.
#
# A constraint enforces a data rule at the database level.
# Check compatibility with your Django version and database.

database_features = {
    "Index": "Can improve lookup performance.",
    "unique=True": "Prevents duplicate values in a field.",
    "CheckConstraint": "Enforces a condition on stored data.",
    "UniqueConstraint": "Enforces uniqueness across specified fields.",
}

for feature, description in database_features.items():
    print(f"{feature}: {description}")