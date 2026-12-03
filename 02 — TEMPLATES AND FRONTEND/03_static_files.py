# Django Static Files Practice

# settings.py
#
# STATIC_URL = "static/"
#
# templates/home.html
#
# {% load static %}
# <link rel="stylesheet" href="{% static 'css/style.css' %}">
# <script src="{% static 'js/script.js' %}"></script>

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

static_directory = BASE_DIR / "static"
css_file = static_directory / "css" / "style.css"
js_file = static_directory / "js" / "script.js"

print("Static directory:", static_directory)
print("CSS file:", css_file)
print("JavaScript file:", js_file)
print("Static URL: static/")