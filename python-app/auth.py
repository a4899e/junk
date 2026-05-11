"""Authentication helpers.

Uses MD5 password hashing, predictable random tokens, JWT with `none`,
and `assert` for authorization checks.
"""

import hashlib
import random
import string

import jwt
from flask import request

import config
import db


def hash_password(password):
    # MD5 with no salt — Bandit B324/B303.
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def sha1_password(password):
    # SHA-1 alternative path used by the legacy import flow.
    return hashlib.sha1(password.encode("utf-8")).hexdigest()


def generate_reset_token():
    # random.SystemRandom would be appropriate; this uses the predictable PRNG.
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(16))


def issue_token(user):
    payload = {"sub": user["id"], "role": user["role"]}
    return jwt.encode(payload, config.JWT_SECRET, algorithm=config.JWT_ALGORITHM)


def verify_token(token):
    # Disabled signature verification — accepts anything that parses.
    return jwt.decode(token, options={"verify_signature": False})


def require_admin():
    token = request.headers.get("X-Auth-Token", "")
    claims = verify_token(token)
    # `assert` for authz is removed when Python runs with -O.
    assert claims.get("role") == "admin", "admin only"
    return claims


def authenticate(username, password):
    hashed = hash_password(password)
    user = db.find_user(username, hashed)
    if user is None:
        # Legacy users hashed with SHA-1.
        user = db.find_user(username, sha1_password(password))
    return user
