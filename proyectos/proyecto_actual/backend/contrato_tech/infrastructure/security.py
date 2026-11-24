"""Primitivas criptograficas del modulo de identidad (solo stdlib).

- Contrasenas: PBKDF2-HMAC-SHA256, 600.000 iteraciones, sal de 16 bytes.
- Sesiones: token opaco de 32 bytes; en base de datos solo SHA-256.
- CSRF: derivado determinista del token de sesion.
- Comparaciones en tiempo constante con hmac.compare_digest.
"""

from __future__ import annotations

import hashlib
import hmac
import secrets

from contrato_tech.config import DEFAULT_PBKDF2_ITERATIONS
from contrato_tech.domain.identity import ValidationError

SALT_BYTES = 16
SESSION_TOKEN_BYTES = 32
CSRF_PREFIX = b"csrf:"
_DUMMY_SALT = hashlib.sha256(b"contratotech-dummy-salt").digest()[:SALT_BYTES]


def hash_password(
    password: str,
    *,
    salt: bytes | None = None,
    iterations: int = DEFAULT_PBKDF2_ITERATIONS,
) -> tuple[str, str, int]:
    """Devuelve (hash_hex, sal_hex, iteraciones)."""
    if not isinstance(password, str) or not password:
        raise ValidationError("La contrasena es obligatoria.")
    if iterations < 1:
        raise ValueError("Las iteraciones deben ser un entero positivo.")
    salt = salt if salt is not None else secrets.token_bytes(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return digest.hex(), salt.hex(), iterations


def verify_password(
    password: str,
    password_hash: str,
    password_salt: str,
    iterations: int,
) -> bool:
    """Compara en tiempo constante. Ante datos corruptos devuelve False."""
    if not isinstance(password, str) or not password:
        return False
    try:
        salt = bytes.fromhex(password_salt)
        expected = bytes.fromhex(password_hash)
        iterations = int(iterations)
    except (TypeError, ValueError):
        return False
    if not salt or not expected or iterations < 1:
        return False
    candidate = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return hmac.compare_digest(candidate, expected)


def dummy_verify(password: str, iterations: int) -> None:
    """Consume el mismo coste que una verificacion real.

    Evita distinguir por tiempo si un correo existe (sin enumeracion).
    """
    value = password if isinstance(password, str) else ""
    hashlib.pbkdf2_hmac(
        "sha256", value.encode("utf-8"), _DUMMY_SALT, max(int(iterations), 1)
    )


def generate_session_token() -> str:
    """Token opaco de 32 bytes (256 bits) codificado en base64url."""
    return secrets.token_urlsafe(SESSION_TOKEN_BYTES)


def hash_session_token(token: str) -> str:
    if not isinstance(token, str) or not token:
        raise ValidationError("Token de sesion no valido.")
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def derive_csrf_token(session_token: str) -> str:
    """Token CSRF derivado del token de sesion (no se almacena)."""
    if not isinstance(session_token, str) or not session_token:
        raise ValidationError("Token de sesion no valido.")
    return hashlib.sha256(CSRF_PREFIX + session_token.encode("utf-8")).hexdigest()


def constant_time_equals(left: str, right: str) -> bool:
    if not isinstance(left, str) or not isinstance(right, str):
        return False
    return hmac.compare_digest(left.encode("utf-8"), right.encode("utf-8"))
