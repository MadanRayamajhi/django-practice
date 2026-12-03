# Django Models and Database

This folder contains my practice work on Django models, database relationships, migrations, ORM queries, SQL, PostgreSQL, and database optimization.

## Topics Covered

### 01. Model Fields
- Common Django model fields
- Field types and default values
- Field options and string representations

### 02. Migrations
- Creating migrations with `makemigrations`
- Applying migrations with `migrate`
- Checking migration status
- Inspecting migration SQL

### 03. Database Relationships
- `ForeignKey`
- `OneToOneField`
- `ManyToManyField`
- Related objects and reverse relationships

### 04. QuerySet and ORM
- Creating and retrieving records
- Filtering and updating records
- Deleting records
- Counting and checking records

### 05. Filtering and Ordering
- QuerySet filtering
- Field lookups
- Excluding records
- Ascending and descending ordering

### 06. Aggregation and Annotation
- `Count`, `Sum`, `Avg`, `Max`, and `Min`
- `aggregate()`
- `annotate()`
- Calculated database values

### 07. Transactions and Atomic
- Database transactions
- `transaction.atomic()`
- Commit and rollback
- `select_for_update()`

### 08. Indexes and Constraints
- Database indexes
- Unique fields and constraints
- Check constraints
- Data integrity

### 09. SQL and PostgreSQL
- SQL query fundamentals
- PostgreSQL configuration
- Django PostgreSQL driver
- Executing database queries safely

### 10. Database Optimization
- `select_related()`
- `prefetch_related()`
- Reducing unnecessary database queries
- Query execution plans
- Measuring performance

## Technologies Used

- Python
- Django
- Django ORM
- SQL
- PostgreSQL
- Git and GitHub

## Learning Goal

To understand how Django manages relational databases, perform efficient database queries, maintain data integrity, and optimize database performance for backend applications.

## Basic Commands

Create migrations:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

Check migration status:

```bash
python manage.py showmigrations
```

Open the Django shell:

```bash
python manage.py shell
```

## Important Note

The Python files in this folder are practice notes and examples. Django-specific model code belongs in an application's `models.py`, while ORM examples should be run in a Django shell, view, or suitable application context.

PostgreSQL examples require a PostgreSQL server and the appropriate Python driver. Back up important data before making database changes.

## Author

**Madan Rayamajhi**

GitHub: [MadanRayamajhi](https://github.com/MadanRayamajhi)
