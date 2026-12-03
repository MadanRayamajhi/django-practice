# Django Forms and Validation Practice

# forms.py
#
# from django import forms
#
# class ContactForm(forms.Form):
#     name = forms.CharField(max_length=100)
#     email = forms.EmailField()
#     message = forms.CharField(widget=forms.Textarea)
#
# views.py
#
# from django.shortcuts import render
# from .forms import ContactForm
#
# def contact(request):
#     if request.method == "POST":
#         form = ContactForm(request.POST)
#         if form.is_valid():
#             name = form.cleaned_data["name"]
#             email = form.cleaned_data["email"]
#             message = form.cleaned_data["message"]
#     else:
#         form = ContactForm()
#
#     return render(request, "contact.html", {"form": form})

form_fields = {
    "name": "CharField",
    "email": "EmailField",
    "message": "CharField with Textarea",
}

for field, field_type in form_fields.items():
    print(f"{field}: {field_type}")

print("Django forms validate user input.")