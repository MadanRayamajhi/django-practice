# Django Class-Based Generic Views Practice

# views.py
#
# from django.urls import reverse_lazy
# from django.views.generic import (
#     ListView,
#     DetailView,
#     CreateView,
#     UpdateView,
#     DeleteView,
# )
# from .models import Product
#
# class ProductListView(ListView):
#     model = Product
#     template_name = "store/product_list.html"
#     context_object_name = "products"
#
# class ProductDetailView(DetailView):
#     model = Product
#     template_name = "store/product_detail.html"
#
# class ProductCreateView(CreateView):
#     model = Product
#     fields = ["name", "price", "stock"]
#     template_name = "store/product_form.html"
#     success_url = reverse_lazy("product-list")
#
# class ProductUpdateView(UpdateView):
#     model = Product
#     fields = ["name", "price", "stock"]
#     template_name = "store/product_form.html"
#     success_url = reverse_lazy("product-list")
#
# class ProductDeleteView(DeleteView):
#     model = Product
#     template_name = "store/product_confirm_delete.html"
#     success_url = reverse_lazy("product-list")
#
# urls.py
#
# from django.urls import path
# from .views import ProductListView, ProductDetailView
#
# urlpatterns = [
#     path("products/", ProductListView.as_view(), name="product-list"),
#     path(
#         "products/<int:pk>/",
#         ProductDetailView.as_view(),
#         name="product-detail",
#     ),
# ]

generic_views = [
    "ListView",
    "DetailView",
    "CreateView",
    "UpdateView",
    "DeleteView",
]

for view in generic_views:
    print("Django generic view:", view)