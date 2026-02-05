from django.utils.csp import CSP

# CORS
INSTALLED_APPS.extend(["corsheaders"])
MIDDLEWARE.insert(0, "corsheaders.middleware.CorsMiddleware")

CORS_ALLOWED_ORIGINS = env.list("CORS_ALLOWED_ORIGINS")

# Content Security Policy
MIDDLEWARE.extend(["django.middleware.csp.ContentSecurityPolicyMiddleware"])

SECURE_CSP = {
    "default-src": [CSP.SELF],
    "script-src": [CSP.SELF, CSP.NONCE],
    "style-src": [CSP.SELF, CSP.NONCE],
    "img-src": [CSP.SELF, "data:"],
    "connect-src": [CSP.SELF],
    "font-src": [CSP.SELF],
    "frame-ancestors": [CSP.SELF],
}

# Common Security Headers
SECURE_CONTENT_TYPE_NOSNIFF = True
