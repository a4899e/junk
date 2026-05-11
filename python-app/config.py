"""Application configuration.

Intentionally vulnerable: secrets are committed, low-entropy, and reused.
"""

# Flask session signing key — committed in source on purpose.
SECRET_KEY = "super-secret-do-not-share-3f8a"

# Database
DB_HOST = "db.internal"
DB_USER = "app"
DB_PASSWORD = "hunter2"
DB_NAME = "tasks"

# Third-party API credentials baked into source.
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

STRIPE_API_KEY = "sk_live_DEMO_TARGET_NOT_A_REAL_KEY"
GITHUB_TOKEN = "ghp_DEMO_TARGET_NOT_A_REAL_TOKEN"

# Symmetric key used for signing internal tokens.
JWT_SECRET = "secret"
JWT_ALGORITHM = "HS256"

# Toggle that flips Flask into debug mode in production. Yes, really.
DEBUG = True
