from typing import cast

import yaml

from constants import PROJECT_ROOT, TEMPLATES_DIR
from utils import (
    copy_file,
    copy_tree,
    read_file,
    run_cmd,
    safe_append,
    write_file,
)


def init_env() -> None:
    """Initialize UV environment and install dependencies."""
    pyproject_path = PROJECT_ROOT / "pyproject.toml"
    venv_path = PROJECT_ROOT / ".venv"

    if not pyproject_path.exists():
        print("Initializing UV project...")
        run_cmd("uv init --no-workspace", PROJECT_ROOT)

        main_file = PROJECT_ROOT / "main.py"
        if main_file.exists():
            main_file.unlink()

    if venv_path.exists():
        print("Virtual environment already exists. Skipping dependency installation.")
        return

    # Add Dependencies
    dependencies = cast(
        dict[str, list[str]],
        yaml.safe_load(read_file(TEMPLATES_DIR / "dependencies.yaml")),
    )

    prod_deps = " ".join(dependencies["production"])
    dev_deps = " ".join(dependencies["development"])

    print("Installing production dependencies...")
    run_cmd(f"uv add {prod_deps}", PROJECT_ROOT)
    print("Installing dev dependencies...")
    run_cmd(f"uv add --dev {dev_deps}", PROJECT_ROOT)


def scaffold_project() -> None:
    """Run django-admin commands to create the core structure."""
    manage_py = PROJECT_ROOT / "manage.py"
    if manage_py.exists():
        print("Django project already scaffolded. Skipping django-admin commands.")
        return

    print("Scaffolding Django project...")
    run_cmd("uv run django-admin startproject config .", PROJECT_ROOT)

    apps = ["core", "users"]
    for app in apps:
        app_path = PROJECT_ROOT / "apps" / app
        if not app_path.exists():
            run_cmd(f"uv run django-admin startapp {app} apps/{app}", PROJECT_ROOT)

    # Prepare default settings path
    config_dir = PROJECT_ROOT / "config"
    settings_path = config_dir / "settings.py"

    if settings_path.exists():
        default_settings = read_file(settings_path)

        components_dir = config_dir / "settings" / "components"
        components_dir.mkdir(parents=True, exist_ok=True)

        write_file(
            config_dir / "settings" / "components" / "default.py", default_settings
        )

        settings_path.unlink()


def copy_templates() -> None:
    """Copy files from templates/ to PROJECT_ROOT."""
    print("Applying templates...")

    # Standard directories
    for folder in ["config", "apps", "api"]:
        src_path = TEMPLATES_DIR / folder
        if src_path.exists():  # Ensure source exists before copying
            copy_tree(src_path, PROJECT_ROOT / folder)

    # Special handling for .github (templates/github_tpl -> backend/.github)
    github_src = TEMPLATES_DIR / "github_tpl"
    if github_src.exists():
        copy_tree(github_src, PROJECT_ROOT / ".github")

    # Docker Files
    docker_src = TEMPLATES_DIR / "docker"
    if docker_src.exists():
        for f in ["Dockerfile", "docker-compose.yml", ".dockerignore"]:
            copy_file(docker_src / f, PROJECT_ROOT / f)

    # Environment
    env_example = TEMPLATES_DIR / ".env.example"
    target_env = PROJECT_ROOT / ".env"
    if env_example.exists() and not target_env.exists():
        copy_file(env_example, target_env)

    # pyproject.toml appends
    appends_dir = TEMPLATES_DIR / "appends"
    if appends_dir.exists():
        # Mapping of filenames to markers that should exist in the TOML
        toml_appends = {
            "pyproject_ruff.toml": "[tool.ruff]",
            "pyproject_mypy.toml": "[tool.mypy]",
            "pyproject_bandit.toml": "[tool.bandit]",
            "pyproject_pytest.toml": "[tool.pytest.ini_options]",
        }
        for filename, marker in toml_appends.items():
            append_path = appends_dir / filename
            if append_path.exists():
                safe_append(
                    PROJECT_ROOT / "pyproject.toml", read_file(append_path), marker
                )

        # Pre-commit config (templates/pre-commit-config.yaml.tpl -> backend/.pre-commit-config.yaml)
        copy_file(
            TEMPLATES_DIR / "pre-commit-config.yaml.tpl",
            PROJECT_ROOT / ".pre-commit-config.yaml",
        )

        # .gitignore appends (templates/appends/gitignore.tpl -> backend/.gitignore)
        gi_append = appends_dir / "gitignore.tpl"
        if gi_append.exists():
            # Use the first non-empty line as a marker
            lines = [line for line in read_file(gi_append).splitlines() if line.strip()]
            if lines:
                safe_append(PROJECT_ROOT / ".gitignore", read_file(gi_append), lines[0])


def finalize_project(run_server: bool = True, skip_migrations: bool = False) -> None:
    """Finalize project setup: migrations, linting, server."""
    print("Finalizing setup...")

    # Pre-commit install
    try:
        run_cmd("uv run pre-commit install", PROJECT_ROOT)
    except Exception:
        print("Skipping pre-commit install")

    # Database
    if not skip_migrations:
        print("Running migrations...")
        run_cmd("uv run python manage.py makemigrations", PROJECT_ROOT)
        run_cmd("uv run python manage.py migrate", PROJECT_ROOT)
    else:
        print("Skipping migrations as requested.")

    # Linter
    print("Running Linter...")
    try:
        run_cmd("uv run ruff check --fix", PROJECT_ROOT)
    except Exception:
        print("Linter found issues or failed.")

    print("\nSetup Completed Successfully!")

    if run_server:
        print("Starting Development Server...")
        run_cmd("uv run python manage.py runserver", PROJECT_ROOT)
