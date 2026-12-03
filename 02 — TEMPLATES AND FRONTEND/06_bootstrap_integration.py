# Django Bootstrap Integration Practice

# Add Bootstrap CSS inside templates/base.html:
#
# <link
#     href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
#     rel="stylesheet"
# >
#
# Example Bootstrap card:
#
# <div class="container mt-4">
#     <div class="card">
#         <div class="card-body">
#             <h5 class="card-title">{{ product.name }}</h5>
#             <p class="card-text">{{ product.description }}</p>
#             <a href="#" class="btn btn-primary">View Product</a>
#         </div>
#     </div>
# </div>

bootstrap_components = [
    "Container",
    "Navbar",
    "Card",
    "Button",
    "Form",
    "Grid",
]

for component in bootstrap_components:
    print("Bootstrap component:", component)

print("Bootstrap helps create responsive Django interfaces.")