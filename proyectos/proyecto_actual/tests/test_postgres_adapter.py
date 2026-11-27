"""Pruebas unitarias del adaptador PostgreSQL / Supabase (sin red)."""

from __future__ import annotations

import os
import unittest
from pathlib import Path
from unittest import mock

import _support

from contrato_tech.config import DEFAULT_PG_MIGRATIONS_DIR, Settings
from contrato_tech.infrastructure.db import (
    normalize_postgres_dsn,
    translate_qmark_to_pyformat,
)


class QueryTranslationTest(unittest.TestCase):
    def test_traduce_marcadores_fuera_de_literales(self) -> None:
        sql = "SELECT * FROM users WHERE LOWER(email) = LOWER(?) AND status = ?"
        self.assertEqual(
            translate_qmark_to_pyformat(sql),
            "SELECT * FROM users WHERE LOWER(email) = LOWER(%s) AND status = %s",
        )

    def test_preserva_literales_comentarios_y_dollar_quoting(self) -> None:
        sql = (
            "SELECT '?' AS q, 'it''s ?' AS esc, \"col?\" FROM t "
            "-- comentario ? %\n"
            "/* bloque ? % */ "
            "WHERE code LIKE 'CT-%' AND id = ? AND body = $$hola ? % $$"
        )
        expected = (
            "SELECT '?' AS q, 'it''s ?' AS esc, \"col?\" FROM t "
            "-- comentario ? %\n"
            "/* bloque ? % */ "
            "WHERE code LIKE 'CT-%' AND id = %s AND body = $$hola ? % $$"
        )
        self.assertEqual(translate_qmark_to_pyformat(sql), expected)

    def test_escapa_porcentajes_fuera_de_literales(self) -> None:
        sql = "SELECT 10 % 3 FROM t WHERE id = ?"
        self.assertEqual(
            translate_qmark_to_pyformat(sql),
            "SELECT 10 %% 3 FROM t WHERE id = %s",
        )


class PostgresConfigTest(unittest.TestCase):
    def test_normalize_dsn_agrega_sslmode_en_hosts_remotos(self) -> None:
        dsn = "postgresql://postgres:secret@db.example.supabase.co:5432/postgres"
        normalized = normalize_postgres_dsn(dsn)
        self.assertIn("sslmode=require", normalized)

    def test_normalize_dsn_respeta_sslmode_y_localhost(self) -> None:
        remote_with_ssl = (
            "postgresql://postgres:secret@db.example.supabase.co:5432/postgres?sslmode=verify-full"
        )
        self.assertEqual(
            normalize_postgres_dsn(remote_with_ssl), remote_with_ssl
        )
        local = "postgresql://postgres:secret@localhost:5432/postgres"
        self.assertNotIn("sslmode=", normalize_postgres_dsn(local))

    def test_normalize_dsn_rechaza_esquema_invalido(self) -> None:
        with self.assertRaises(ValueError):
            normalize_postgres_dsn("sqlite:///local.db")

    def test_settings_from_env_lee_database_url_y_oculta_repr(self) -> None:
        secret = "SuperSecretoPrueba-2026"
        url = f"postgresql://postgres:{secret}@db.example.supabase.co:6543/postgres"
        with mock.patch.dict(
            os.environ, {"CONTRATOTECH_DATABASE_URL": url}, clear=False
        ):
            settings = Settings.from_env()
        self.assertTrue(settings.uses_postgres())
        self.assertEqual(settings.database_url, url)
        self.assertNotIn(secret, repr(settings))

        with mock.patch.dict(
            os.environ,
            {"CONTRATOTECH_DATABASE_URL": "", "DATABASE_URL": url},
            clear=False,
        ):
            fallback = Settings.from_env()
        self.assertEqual(fallback.database_url, url)


class PostgresMigrationsSecurityTest(unittest.TestCase):
    def test_migraciones_pg_cumplen_rls_search_path_y_revoke(self) -> None:
        expected_files = (
            "001_identity.sql",
            "002_contracts.sql",
            "003_deliverables.sql",
            "004_draft_contract_delete.sql",
        )
        self.assertTrue(DEFAULT_PG_MIGRATIONS_DIR.is_dir())
        for filename in expected_files:
            path = Path(DEFAULT_PG_MIGRATIONS_DIR) / filename
            self.assertTrue(path.is_file(), f"Falta {filename}")
            content = path.read_text(encoding="utf-8")
            self.assertIn("SET search_path = ''", content, filename)
            if filename != "004_draft_contract_delete.sql":
                self.assertIn("ENABLE ROW LEVEL SECURITY", content, filename)
                self.assertIn("REVOKE ALL ON TABLE", content, filename)


if __name__ == "__main__":
    unittest.main()
