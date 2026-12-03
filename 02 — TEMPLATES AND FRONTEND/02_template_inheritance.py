# Django Template Inheritance Practice

# templates/base.html
#
# <!DOCTYPE html>
# <html lang="en">
# <head>
#     <title>{% block title %}My Website{% endblock %}</title>
# </head>
# <body>
#     <header>
#         <h1>My Django Website</h1>
#     </header>
#
#     <main>
#         {% block content %}{% endblock %}
#     </main>
# </body>
# </html>

# templates/home.html
#
# {% extends "base.html" %}
#
# {% block title %}Home Page{% endblock %}
#
# {% block content %}
#     <h2>Welcome to my website!</h2>
#     <p>This page inherits the base template.</p>
# {% endblock %}

base_template = "base.html"
child_template = "home.html"

print("Base template:", base_template)
print("Child template:", child_template)
print("The child template reuses the base layout.")