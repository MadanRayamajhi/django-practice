from django.contrib.auth.forms import PasswordResetForm


def validate_reset_email(email):
    form = PasswordResetForm(data={"email": email})

    if form.is_valid():
        print("Password reset form is valid.")
        return True

    print(form.errors)
    return False