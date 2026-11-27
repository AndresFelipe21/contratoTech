"""Pruebas de las primitivas de seguridad (RF-01, DP-25)."""

from __future__ import annotations

import unittest

import _support  # noqa: F401 - configura sys.path del paquete

from contrato_tech.config import DEFAULT_PBKDF2_ITERATIONS
from contrato_tech.domain.identity import (
    PASSWORD_MIN_LENGTH,
    ValidationError,
    validate_password,
)
from contrato_tech.infrastructure.security import (
    constant_time_equals,
    derive_csrf_token,
    generate_session_token,
    hash_password,
    hash_session_token,
    verify_password,
)

TEST_ITERATIONS = 1_000
PASSWORD = "ClaveDePrueba-2026"


class PasswordHashingTest(unittest.TestCase):
    def test_hash_y_verificacion(self) -> None:
        password_hash, salt, iterations = hash_password(
            PASSWORD, iterations=TEST_ITERATIONS
        )
        self.assertEqual(iterations, TEST_ITERATIONS)
        self.assertEqual(len(salt), 32)  # 16 bytes en hexadecimal
        self.assertTrue(
            verify_password(PASSWORD, password_hash, salt, iterations)
        )
        self.assertFalse(
            verify_password("OtraClave-2026-x", password_hash, salt, iterations)
        )

    def test_sal_distinta_por_usuario(self) -> None:
        first_hash, first_salt, _ = hash_password(PASSWORD, iterations=TEST_ITERATIONS)
        second_hash, second_salt, _ = hash_password(PASSWORD, iterations=TEST_ITERATIONS)
        self.assertNotEqual(first_salt, second_salt)
        self.assertNotEqual(first_hash, second_hash)
        self.assertTrue(verify_password(PASSWORD, first_hash, first_salt, TEST_ITERATIONS))
        self.assertTrue(verify_password(PASSWORD, second_hash, second_salt, TEST_ITERATIONS))

    def test_iteraciones_por_defecto_son_600000(self) -> None:
        self.assertEqual(DEFAULT_PBKDF2_ITERATIONS, 600_000)
        password_hash, salt, iterations = hash_password(PASSWORD)
        self.assertEqual(iterations, 600_000)
        self.assertTrue(verify_password(PASSWORD, password_hash, salt, iterations))

    def test_datos_corruptos_no_autentican(self) -> None:
        self.assertFalse(verify_password(PASSWORD, "zz", "zz", TEST_ITERATIONS))
        self.assertFalse(verify_password(PASSWORD, "", "", TEST_ITERATIONS))

    def test_politica_de_contrasena(self) -> None:
        self.assertEqual(PASSWORD_MIN_LENGTH, 6)
        self.assertEqual(validate_password(PASSWORD), PASSWORD)
        self.assertEqual(validate_password("123456"), "123456")
        with self.assertRaises(ValidationError):
            validate_password("12345")  # 5 caracteres
        with self.assertRaises(ValidationError):
            validate_password("            ")
        with self.assertRaises(ValidationError):
            validate_password(None)


class SessionTokenTest(unittest.TestCase):
    def test_token_opaco_y_hash(self) -> None:
        token = generate_session_token()
        self.assertGreaterEqual(len(token), 43)  # 32 bytes en base64url
        digest = hash_session_token(token)
        self.assertNotEqual(digest, token)
        self.assertEqual(len(digest), 64)  # SHA-256 hexadecimal
        self.assertEqual(digest, hash_session_token(token))
        self.assertNotEqual(digest, hash_session_token(generate_session_token()))

    def test_tokens_distintos(self) -> None:
        self.assertNotEqual(generate_session_token(), generate_session_token())

    def test_csrf_derivado_del_token(self) -> None:
        token = generate_session_token()
        csrf = derive_csrf_token(token)
        self.assertEqual(csrf, derive_csrf_token(token))
        self.assertNotEqual(csrf, token)
        self.assertNotEqual(csrf, hash_session_token(token))
        self.assertNotEqual(csrf, derive_csrf_token(generate_session_token()))

    def test_comparacion_tiempo_constante(self) -> None:
        self.assertTrue(constant_time_equals("abc", "abc"))
        self.assertFalse(constant_time_equals("abc", "abd"))
        self.assertFalse(constant_time_equals("abc", "abcd"))
        self.assertFalse(constant_time_equals(None, "abc"))


if __name__ == "__main__":
    unittest.main()
