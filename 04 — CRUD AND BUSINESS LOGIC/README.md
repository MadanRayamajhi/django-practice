# Django CRUD and Business Logic

This folder contains my practice work on Django CRUD operations, generic class-based views, service layers, custom managers, QuerySets, signals, and model methods.

## Topics Covered

### 01. Create Records
- Creating model instances
- Using `objects.create()`
- Saving model instances
- Bulk record creation

### 02. Read and List
- Retrieving records with QuerySets
- Using `all()`, `get()`, and `filter()`
- Checking whether records exist
- Handling missing records

### 03. Update Records
- Updating model instances
- Saving changes with `save()`
- Using QuerySet `update()`
- Updating selected fields

### 04. Delete Records
- Deleting individual records
- Deleting filtered records
- Verifying records before deletion

### 05. Class-Based Generic Views
- `ListView`
- `DetailView`
- `CreateView`
- `UpdateView`
- `DeleteView`

### 06. Service Layer
- Separating business logic from views
- Validating business rules
- Coordinating database operations
- Managing transactions

### 07. Custom Managers and QuerySets
- Creating custom QuerySet methods
- Reusing common filters
- Defining custom model managers

### 08. Signals and Model Methods
- Defining model methods
- Implementing `__str__()`
- Using `pre_save` and `post_save`
- Registering signal handlers

## Technologies Used

- Python
- Django
- Django ORM
- Django Class-Based Views
- Git and GitHub

## Learning Goal

To build maintainable Django applications by implementing CRUD operations, reusable business logic, generic views, custom QuerySets, and model signals.

## Basic Commands

Create database migrations:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

Run the development server:

```bash
python manage.py runserver
```

Open the Django shell:

```bash
python manage.py shell
```

## Important Note

The Python files in this folder are practice notes and examples. Django-specific code should be integrated into the appropriate application files, such as `models.py`, `views.py`, `services.py`, `signals.py`, `apps.py`, and `urls.py`, before using it in a working application.

Always validate user input and permissions before creating, updating, or deleting database records.

## Author

**Madan Rayamajhi**

GitHub: [MadanRayamajhi](https://github.com/MadanRayamajhi)
