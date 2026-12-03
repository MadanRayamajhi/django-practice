# Django Migrations Practice

# After creating or changing models, run:
#
# python manage.py makemigrations
# python manage.py migrate
#
# View migration status:
# python manage.py showmigrations
#
# Generate SQL for a migration:
# python manage.py sqlmigrate store 0001
#
# Replace "store" and "0001" with your app and migration name.

migration_commands = [
    "python manage.py makemigrations",
    "python manage.py migrate",
    "python manage.py showmigrations",
    "python manage.py sqlmigrate store 0001",
]

for command in migration_commands:
    print(command)