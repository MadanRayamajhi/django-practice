SOCIAL_AUTH_STEPS = [
    "Install social-auth-app-django",
    "Add social_django to INSTALLED_APPS",
    "Configure authentication backends",
    "Set OAuth credentials using environment variables",
    "Configure provider callback URLs",
    "Run database migrations",
]


def display_setup_steps():
    for number, step in enumerate(SOCIAL_AUTH_STEPS, start=1):
        print(f"{number}. {step}")


if __name__ == "__main__":
    display_setup_steps()