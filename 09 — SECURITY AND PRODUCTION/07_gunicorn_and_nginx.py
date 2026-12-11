
"""
Gunicorn and Nginx production deployment reference.

Install Gunicorn:
pip install gunicorn

Example Gunicorn command from the Django project root:
gunicorn config.wsgi:application --bind 127.0.0.1:8000 --workers 3

Replace 'config' with your Django project's actual project package.
"""

NGINX_EXAMPLE = r"""
server {
    listen 80;
    server_name example.com;

    location /static/ {
        alias /srv/myapp/staticfiles/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
"""

if __name__ == "__main__":
    print("Example Gunicorn command:")
    print(
        "gunicorn config.wsgi:application "
        "--bind 127.0.0.1:8000 --workers 3"
    )
    print("\nExample Nginx configuration:")
    print(NGINX_EXAMPLE)
