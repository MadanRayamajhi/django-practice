# Django Template Language (DTL)

# In a Django template:
#
# <h1>Hello, {{ name }}</h1>
#
# {% if age >= 18 %}
#     <p>You are an adult.</p>
# {% else %}
#     <p>You are under 18.</p>
# {% endif %}
#
# {% for skill in skills %}
#     <p>{{ skill }}</p>
# {% endfor %}

context = {
    "name": "Madan",
    "age": 22,
    "skills": ["Python", "Django", "HTML", "CSS"],
}

print("Name:", context["name"])
print("Age:", context["age"])

if context["age"] >= 18:
    print("You are an adult.")
else:
    print("You are under 18.")

print("Skills:")
for skill in context["skills"]:
    print("-", skill)