# Django REST Starter

A personal Django REST Framework starter template designed for professional web applications.

## 🚀 Key Features

- **Pre-configured DX**: Full setup for linting (Ruff), type checking (Mypy), security scanning (Bandit), and testing (Pytest + Factoryboy).
- **Django Tools**: django-extensions, nplusone, django-debug-toolbar, drf-spectacular.
- **Base Utils**: Base Models, Serializers, Mixins, Permissions, Tests etc.
- **Standardized API Envelope**: Every response follows a consistent JSON structure.
- **Pre-configured Auth**: Configured Auth System (drf-auth-kit) with Permissions (drf-access-policy).
- **Health-Checks**: Health check url (django-health-check).
- **Logging**: Configured Logging with a consistent format.
- **Optional**: Quickly configure Cache, Tasks and Sentry in .env file.

## 📂 Generated Project Structure

```text
├── api/                # API versioning and entry points (v1, v2)
├── apps/               # Business logic modules
│   ├── core/           # Shared utilities (exceptions, renderers, pagination, middleware)
│   └── users/          # Custom user model and authentication logic
├── config/             # Project configuration
│   └── settings/       # Modular settings (base, api, database, security, etc.)
├── templates/          # Source templates for the generator
├── main.py             # Automated setup and project generation script
└── pyproject.toml      # Project dependencies and tool configurations
```


## ⚙️ Getting Started

This project uses **[uv](https://github.com/astral-sh/uv)** for high-performance dependency management.

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   ```

2. **Run the setup script**:
   ```bash
   # Standard setup (skips slow steps if backend exists)
   python main.py

   # Full rebuild from scratch
   python main.py --fresh

   # Update templates only (skips env/scaffold)
   python main.py --templates-only

   # Skip database migrations
   python main.py --no-migrations

   # Run without starting server
   python main.py --no-server
   ```

3. **Configuration**
   Configure the environment in .env file.

4. **Verify Installation**:
   Visit `http://localhost:8000/` to see the project in action.

## 🧪 Running Dev Tools

```bash
cd backend
uv run ruff check --fix
uv run mypy .
uv run pytest
uv run manage.py shell_plus
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
