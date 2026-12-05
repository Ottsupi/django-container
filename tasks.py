import os
import sys
from pathlib import Path

import django
from django.db import connection
from invoke import Collection, task

# Reads environment

ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
PROJECT_NAME = os.getenv("PROJECT_NAME")
APP_ENV = os.getenv("ENVIRONMENT")


# --- Root Tasks ---


@task
def install(c):
    """Install development dependencies."""
    req_file = ROOT_DIR / "requirements/requirements.dev.txt"
    c.run(f"pip install --no-cache-dir -r {req_file}")


@task
def run(c, host="0.0.0.0", port=8000):
    """Run the Django development server."""
    with c.cd(str(SRC_DIR)):
        c.run(f"python manage.py runserver_plus {host}:{port}", pty=True)


@task
def superuser(c):
    """Create a Django superuser."""
    with c.cd(str(SRC_DIR)):
        c.run("python manage.py createsuperuser", pty=True)


@task
def static(c):
    """Collect static files."""
    with c.cd(str(SRC_DIR)):
        c.run("python manage.py collectstatic", pty=True)


@task
def app(c, name=None):
    """Create a new Django app inside src/apps/."""
    if not name:
        name = input("What is the name of the app? ").strip()

    app_dir = SRC_DIR / "apps" / name
    app_dir.mkdir(parents=True, exist_ok=True)

    with c.cd(str(SRC_DIR)):
        c.run(f"python manage.py startapp {name} apps/{name}")

    print(
        f"Don't forget to update the app name in '{app_dir.relative_to(ROOT_DIR)}/apps.py'!"
    )


@task
def shell(c):
    """Launch the Django shell_plus."""
    with c.cd(str(SRC_DIR)):
        c.run("python manage.py shell_plus", pty=True)


@task
def urls(c):
    """Display all project URLs."""
    with c.cd(str(SRC_DIR)):
        c.run("python manage.py show_urls")


# --- Database Tasks ---


@task
def migrations(c):
    """Create new database migrations."""
    with c.cd(str(SRC_DIR)):
        c.run("python manage.py makemigrations", pty=True)


@task
def migrate(c):
    """Apply database migrations."""
    with c.cd(str(SRC_DIR)):
        c.run("python manage.py migrate", pty=True)


@task
def reset(c):
    """Reset the database."""
    src_path = str(SRC_DIR)
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

    django.setup()

    print(
        "You have requested a database reset.\n"
        "This will IRREVERSIBLY DESTROY ALL data in the database.\n"
        f"Environment: {APP_ENV}\n"
        f"Project:     {PROJECT_NAME}\n"
        f"Database:    {connection.settings_dict['NAME']}"
    )

    answer = input("\nAre you sure you want to continue? [Y/N]: ")
    if answer.strip().lower() != "y":
        print("Aborted.")
        return

    with c.cd(src_path):
        c.run("python manage.py reset_db --noinput", pty=True)


# --- Namespace Configuration ---
# Note: Once you define a custom `ns`, Invoke only exposes tasks explicitly added to it.

ns = Collection(install, run, superuser, static, app, shell, urls)

db = Collection("db")
db.add_task(migrations)
db.add_task(migrate)
db.add_task(reset)

ns.add_collection(db)
