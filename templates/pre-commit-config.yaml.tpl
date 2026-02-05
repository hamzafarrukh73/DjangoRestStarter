repos:
-   repo: https://github.com/pre-commit/pre-commit-hooks
    rev: "v6.0.0"
    hooks:
    -   id: trailing-whitespace
    -   id: end-of-file-fixer
    -   id: check-yaml
    -   id: check-added-large-files
    -   id: detect-private-key

-   repo: https://github.com/compilerla/conventional-pre-commit
    rev: "v4.3.0"
    hooks:
    -   id: conventional-pre-commit
        stages: [commit-msg]
        args: ["feat", "fix", "docs", "chore"]

-   repo: https://github.com/astral-sh/ruff-pre-commit
    rev: "v0.15.0"
    hooks:
    -   id: ruff-check
        args: [ --fix ]
    -   id: ruff-format

-   repo: https://github.com/pre-commit/mirrors-mypy
    rev: "v1.19.1"
    hooks:
    -   id: mypy
        additional_dependencies: [
            django-environ,
            django-stubs,
            djangorestframework-stubs,
            types-factory-boy,
            types-requests,
            types-pyyaml
        ]
        exclude: "templates/"
        args: [ --config-file=pyproject.toml ]
