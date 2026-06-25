"""Authentication: password hashing & verification using PBKDF2."""
import hashlib
import os
import binascii
from config import HASH_ITERATIONS, SALT_BYTES


def hash_password(password: str, salt: bytes = None):
    """
    Hash a password using PBKDF2-HMAC-SHA256.
    Returns (hex_hash, hex_salt).
    """
    if salt is None:
        salt = os.urandom(SALT_BYTES)
    elif isinstance(salt, str):
        salt = binascii.unhexlify(salt)

    dk = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, HASH_ITERATIONS
    )
    return binascii.hexlify(dk).decode(), binascii.hexlify(salt).decode()


def verify_password(password: str, stored_hash: str, stored_salt: str) -> bool:
    """Verify a password against a stored hash + salt."""
    computed_hash, _ = hash_password(password, stored_salt)
    # Constant-time comparison
    return hashlib.compare_digest(computed_hash, stored_hash) \
        if hasattr(hashlib, "compare_digest") else computed_hash == stored_hash