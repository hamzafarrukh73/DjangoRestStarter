health_checks = [
    "health_check",
    "health_check.db",
    "health_check.storage",
    "health_check.contrib.migrations",
]

if env.bool("REDIS"):
    health_checks.append("health_check.cache")

INSTALLED_APPS.extend(
    [
        "health_check",
        "health_check.db",
        "health_check.cache",
        "health_check.storage",
        "health_check.contrib.migrations",
    ]
)

HEALTHCHECK_CACHE_KEY = "backend_cache"
