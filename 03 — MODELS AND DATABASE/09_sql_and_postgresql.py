# SQL and PostgreSQL Practice with Django

# Example PostgreSQL settings in settings.py:
#
# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.postgresql",
#         "NAME": "django_practice",
#         "USER": "postgres",
#         "PASSWORD": "your_password",
#         "HOST": "localhost",
#         "PORT": "5432",
#     }
# }
#
# Install the PostgreSQL driver:
# python -m pip install "psycopg[binary]"
#
# Example SQL queries:
#
# SELECT * FROM store_product;
#
# SELECT name, price
# FROM store_product
# WHERE price > 1000
# ORDER BY price DESC;
#
# SELECT COUNT(*)
# FROM store_product;
#
# Use Django ORM for normal application queries.
# Use parameterized queries if executing raw SQL with user input.

sql_examples = {
    "SELECT": "Reads records",
    "INSERT": "Adds records",
    "UPDATE": "Changes records",
    "DELETE": "Removes records",
    "WHERE": "Filters records",
    "ORDER BY": "Sorts records",
    "COUNT": "Counts records",
}

for keyword, purpose in sql_examples.items():
    print(f"{keyword}: {purpose}")