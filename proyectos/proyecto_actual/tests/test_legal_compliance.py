"""Pruebas del modulo 4: cumplimiento normativo, evidencia digital y PQRS."""

from __future__ import annotations

import unittest

from _support import USER_PASSWORD
from contrato_tech.domain.identity import Role
from test_contracts import CONTENT, PARTIES, SCOPE, ContractTestCase


class LegalComplianceTest(ContractTestCase):
    def test_avisos_legales_publicos(self) -> None:
        response = self.request("GET", "/api/v1/legal/notices")
        self.assertEqual(response.status, 200)
        notices = response.json()["notices"]
        self.assertIn("privacy_policy", notices)
        self.assertIn("ecommerce_and_consumer", notices)
        self.assertIn("electronic_evidence", notices)
        self.assertIn("intellectual_property", notices)
        self.assertIn("fintech_disclaimer", notices)

    def test_registro_rechaza_sin_consentimiento_explicito(self) -> None:
        response = self.request(
            "POST",
            "/api/v1/auth/register",
            body={
                "email": "sinconsent@local.test",
                "display_name": "Sin Consentimiento",
                "password": "password123",
                "role": "AC-02",
                "privacy_accepted": False,
            },
        )
        self.assert_error(response, 422, "validation_error")

    def test_habeas_data_consentimiento_rectificacion_y_exportacion(self) -> None:
        reg = self.request(
            "POST",
            "/api/v1/auth/register",
            body={
                "email": "titular@local.test",
                "display_name": "Titular Inicial",
                "password": "password123",
                "role": "AC-02",
                "privacy_accepted": True,
            },
        )
        self.assertEqual(reg.status, 201)
        auth = type("Auth", (), {"token": reg.headers.get("Set-Cookie", "").split("=", 1)[1].split(";", 1)[0], "csrf_token": reg.json()["csrf_token"]})()

        # Rectificacion de nombre (Const. Art. 15, Ley 1581)
        patch = self.request(
            "PATCH",
            "/api/v1/auth/me",
            auth=auth,
            body={"display_name": "Titular Rectificado"},
        )
        self.assertEqual(patch.status, 200)
        self.assertEqual(patch.json()["user"]["display_name"], "Titular Rectificado")

        # Exportacion de datos personales
        exported = self.request("GET", "/api/v1/auth/me/export", auth=auth)
        self.assertEqual(exported.status, 200)
        data = exported.json()
        self.assertEqual(data["user"]["display_name"], "Titular Rectificado")
        self.assertEqual(len(data["consents"]), 1)
        self.assertEqual(data["consents"][0]["policy_version"], "2026.11")

    def test_firma_electronica_version_e_inmutabilidad(self) -> None:
        auth_admin = self.login()
        contract = self._create_contract(auth_admin).json()["contract"]
        cid = contract["id"]

        signed = self.request(
            "POST",
            f"/api/v1/contracts/{cid}/versions/1/sign",
            auth=auth_admin,
            body={"consent_text": "Acepto electronicamente la version 1 del contrato."},
        )
        self.assertEqual(signed.status, 201)
        sig = signed.json()["signature"]
        self.assertEqual(len(sig["document_hash"]), 64)
        self.assertEqual(len(sig["evidence_hash"]), 64)

        # Doble firma del mismo usuario en la misma version -> 409
        dup = self.request(
            "POST",
            f"/api/v1/contracts/{cid}/versions/1/sign",
            auth=auth_admin,
            body={},
        )
        self.assert_error(dup, 409, "version_already_signed")

        listed = self.request(
            "GET", f"/api/v1/contracts/{cid}/versions/1/signatures", auth=auth_admin
        )
        self.assertEqual(listed.status, 200)
        self.assertEqual(listed.json()["count"], 1)

    def test_canal_pqrs_con_radicado_y_respuesta_admin(self) -> None:
        client = self.create_user(Role.CLIENT)
        auth_client = self.login(client.email, USER_PASSWORD)
        created = self.request(
            "POST",
            "/api/v1/pqrs",
            auth=auth_client,
            body={
                "category": "reclamo_garantia",
                "subject": "Solicitud de revision de garantia",
                "description": "El modulo entregado presenta un defecto en la validacion.",
            },
        )
        self.assertEqual(created.status, 201)
        ticket = created.json()["pqrs"]
        self.assertRegex(ticket["radicado"], r"^PQRS-[0-9]{4}-[0-9]{4}$")
        self.assertEqual(ticket["status"], "radicada")

        # Cliente no puede responder su propia PQRS
        denied = self.request(
            "PATCH",
            f"/api/v1/pqrs/{ticket['id']}",
            auth=auth_client,
            body={"status": "resuelta", "response_text": "Auto respuesta"},
        )
        self.assert_error(denied, 403, "forbidden")

        # Admin si responde
        auth_admin = self.login()
        resolved = self.request(
            "PATCH",
            f"/api/v1/pqrs/{ticket['id']}",
            auth=auth_admin,
            body={
                "status": "resuelta",
                "response_text": "Se programo correccion en garantia dentro del plazo legal.",
            },
        )
        self.assertEqual(resolved.status, 200)
        self.assertEqual(resolved.json()["pqrs"]["status"], "resuelta")

    def test_deteccion_clausulas_abusivas_y_catalogo_completo(self) -> None:
        auth = self.login()
        clauses = self.request("GET", "/api/v1/contracts/clauses", auth=auth).json()["clauses"]
        keys = {c["key"] for c in clauses}
        self.assertIn("proteccion_datos", keys)
        self.assertIn("cumplimiento_fintech", keys)

        risky_content = {
            "sections": [
                {
                    "key": "garantias",
                    "text": "El proveedor opera sin garantia alguna y con exoneracion total de responsabilidad.",
                },
                {
                    "key": "propiedad_intelectual",
                    "text": "El autor realiza cesion de derechos morales sobre la obra.",
                },
            ]
        }
        created_contract = self.request(
            "POST",
            "/api/v1/contracts",
            auth=auth,
            body={
                "title": "Contrato con riesgos",
                "scope_summary": SCOPE,
                "content": risky_content,
                "parties": PARTIES,
            },
        )
        self.assertEqual(created_contract.status, 201)
        contract = created_contract.json()["contract"]
        check = self.request(
            "GET", f"/api/v1/contracts/{contract['id']}/legal-check", auth=auth
        )
        self.assertEqual(check.status, 200)
        report = check.json()
        self.assertGreaterEqual(report["warning_count"], 3)

    def test_verificacion_integridad_bitacora_por_admin_y_revisor(self) -> None:
        client = self.create_user(Role.CLIENT)
        auth_client = self.login(client.email, USER_PASSWORD)
        self.assert_error(
            self.request("GET", "/api/v1/audit/verify", auth=auth_client),
            403,
            "forbidden",
        )
        reviewer = self.create_user(Role.REVIEWER)
        auth_reviewer = self.login(reviewer.email, USER_PASSWORD)
        res = self.request("GET", "/api/v1/audit/verify", auth=auth_reviewer)
        self.assertEqual(res.status, 200)
        self.assertTrue(res.json()["valid"])
        self.assertGreater(res.json()["entries_checked"], 0)


if __name__ == "__main__":
    unittest.main()
