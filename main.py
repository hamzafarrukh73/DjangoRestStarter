import argparse
import sys
from pathlib import Path

# Add src to python path to make the internal package importable
sys.path.append(str(Path(__file__).parent / "src"))

from core import (
    copy_templates,
    finalize_project,
    init_env,
    scaffold_project,
)
from utils import generate_structure


def main() -> None:
    parser = argparse.ArgumentParser(description="Django REST Starter")
    parser.add_argument(
        "--fresh",
        action="store_true",
        help="Delete existing backend and start from scratch",
    )
    parser.add_argument(
        "--no-server",
        action="store_true",
        help="Don't start the development server after setup",
    )
    parser.add_argument(
        "--no-migrations",
        action="store_true",
        help="Skip database migrations",
    )
    parser.add_argument(
        "--templates-only",
        action="store_true",
        help="Only sync templates",
    )
    args = parser.parse_args()

    try:
        print("--- Starting Django REST Setup ---")

        if args.templates_only:
            copy_templates()
            print("\nSetup Completed Successfully!")
            input("Press Enter to exit...")
            return

        # Step 0: Base Structure (always needed)
        generate_structure(fresh=args.fresh)

        # Step 1: UV & Deps (Slow - only runs if .venv missing)
        init_env()

        # Step 2: Django Base (Fast - only runs if manage.py missing)
        scaffold_project()

        # Step 3: Template Sync (Always runs, very fast)
        copy_templates()

        # Step 4: Finalize (Always runs)
        finalize_project(
            run_server=not args.no_server, skip_migrations=args.no_migrations
        )
        print("""Do these first:"
        - Cleanup default.py
        - Configure .env
        - Run Tests
        - Push to Git
        """)
        input("Press Enter to exit...")

    except Exception as e:
        print(f"\n[ERROR] Setup failed: {e}")
        input("Press Enter to exit...")
        sys.exit(1)


if __name__ == "__main__":
    main()
