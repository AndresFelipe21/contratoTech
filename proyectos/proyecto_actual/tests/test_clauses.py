"""Pruebas de clausulas y condiciones estructuradas (F-03, RF-03, RN-02).

Cubre validacion estructural, orden por posicion, compatibilidad con el
contenido heredado por secciones, versionado y deteccion legal.
"""

from __future__ import annotations

import unittest

from test_contracts import PARTIES, SCOPE, ContractTestCase

from _support import USER_PASSWORD
from contrato_tech.domain.identity import Role

CLAUSES = [
    {
        "key": "objeto",
        "type": "clause",
        "title": "Objeto del contrato",
        "text": "Desarrollo de una aplicacion web a medida.",
        "required": True,
    },
    {
        "type": "condition",
        "title": "Condicion de pago",
        "text": "Pago contra aceptacion.\nSin anticipo.",
        "required": False,
    },
]


class ClauseTestCase(ContractTestCase):
    def _body(self, clauses):
        return {
            "title": "Contrato con clausulas",
            "scope_summary": SCOPE,
            "content": {"clauses": clauses},
            "parties": PARTIES,
        }

    def _create(self, clauses):
        auth = self.login()
        response = self.request(
            "POST", "/api/v1/contracts", auth=auth, body=self._body(clauses)
        )
        return auth, response

    def _versions(self, auth, contract_id):
        response = self.request(
            "GET", f"/api/v1/contracts/{contract_id}/versions", auth=auth
        )
        self.assertEqual(response.status, 200, response.body)
        return response.json()["versions"]


class ClauseCreationTest(ClauseTestCase):
    def test_alta_guarda_clausulas_estructuradas_en_orden(self) -> None:
        auth, response = self._create(CLAUSES)
        self.assertEqual(response.status, 201, response.body)
        contract_id = response.json()["contract"]["id"]

        content = self._versions(auth, contract_id)[0]["content"]
        self.assertEqual(
            content["clauses"],
            [
                {
                    "key": "objeto",
                    "type": "clause",
                    "title": "Objeto del contrato",
                    "text": "Desarrollo de una aplicacion web a medida.",
                    "required": True,
                },
                {
                    "type": "condition",
                    "title": "Condicion de pago",
                    "text": "Pago contra aceptacion.\nSin anticipo.",
                    "required": False,
                },
            ],
        )

    def test_orden_contractual_es_la_posicion_en_la_lista(self) -> None:
        auth, response = self._create(CLAUSES)
        contract_id = response.json()["contract"]["id"]
        clauses = self._versions(auth, contract_id)[0]["content"]["clauses"]
        self.assertEqual([clause["type"] for clause in clauses], ["clause", "condition"])
        self.assertEqual([clause.get("key") for clause in clauses], ["objeto", None])

    def test_contenido_heredado_por_secciones_sigue_aceptado(self) -> None:
        auth = self.login()
        response = self.request(
            "POST",
            "/api/v1/contracts",
            auth=auth,
            body={
                "title": "Contrato heredado",
                "scope_summary": SCOPE,
                "content": {"sections": [{"key": "objeto", "text": "Texto previo."}]},
                "parties": PARTIES,
            },
        )
        self.assertEqual(response.status, 201, response.body)
        contract_id = response.json()["contract"]["id"]
        content = self._versions(auth, contract_id)[0]["content"]
        self.assertEqual(content["sections"][0]["key"], "objeto")

    def test_validaciones_de_clausulas(self) -> None:
        cases = [
            {"clauses": "no-es-lista"},
            {"clauses": None},
            {"clauses": [{"type": "otro", "title": "Titulo", "text": "Texto"}]},
            {"clauses": [{"type": "clause", "title": "ab", "text": "Texto"}]},
            {"clauses": [{"type": "clause", "title": "Titulo", "text": ""}]},
            {
                "clauses": [
                    {"type": "clause", "title": "Titulo", "text": "Texto", "required": "si"}
                ]
            },
            {
                "clauses": [
                    {"type": "clause", "title": "Titulo", "text": "Texto", "extra": 1}
                ]
            },
            {
                "clauses": [
                    {"key": "Objeto", "type": "clause", "title": "Titulo", "text": "Texto"}
                ]
            },
            {
                "clauses": [
                    {"key": "objeto", "type": "clause", "title": "Uno", "text": "Texto"},
                    {"key": "objeto", "type": "condition", "title": "Dos", "text": "Texto"},
                ]
            },
            {
                "clauses": [
                    {"type": "clause", "title": f"Clausula {index}", "text": "Texto"}
                    for index in range(101)
                ]
            },
        ]
        auth = self.login()
        for change in cases:
            with self.subTest(change=change):
                response = self.request(
                    "POST",
                    "/api/v1/contracts",
                    auth=auth,
                    body={
                        "title": "Contrato invalido",
                        "scope_summary": SCOPE,
                        "content": change,
                        "parties": PARTIES,
                    },
                )
                self.assert_error(response, 422, "validation_error")


class ClauseVersionTest(ClauseTestCase):
    def test_nueva_version_guarda_clausulas_sin_alterar_la_anterior(self) -> None:
        auth, response = self._create(CLAUSES)
        contract_id = response.json()["contract"]["id"]
        updated = [
            {
                "key": "objeto",
                "type": "clause",
                "title": "Objeto actualizado",
                "text": "Alcance ajustado por las partes.",
                "required": True,
            }
        ]
        created = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/versions",
            auth=auth,
            body={
                "change_reason": "Ajuste del objeto contractual acordado.",
                "content": {"clauses": updated},
            },
        )
        self.assertEqual(created.status, 201, created.body)

        versions = self._versions(auth, contract_id)
        self.assertEqual(len(versions), 2)
        self.assertEqual(versions[0]["content"]["clauses"], CLAUSES)
        self.assertEqual(versions[1]["content"]["clauses"], updated)

    def test_detecta_clausulas_abusivas_en_contenido_estructurado(self) -> None:
        clauses = [
            {
                "key": "garantias",
                "type": "clause",
                "title": "Garantias",
                "text": "El proveedor actua sin garantia alguna.",
                "required": True,
            }
        ]
        auth, response = self._create(clauses)
        contract_id = response.json()["contract"]["id"]
        check = self.request(
            "GET", f"/api/v1/contracts/{contract_id}/legal-check", auth=auth
        )
        self.assertEqual(check.status, 200, check.body)
        payload = check.json()
        self.assertEqual(payload["warning_count"], 1)
        self.assertEqual(payload["warnings"][0]["section"], "garantias")

    def test_firma_de_version_con_clausulas_registra_rol_de_membresia(self) -> None:
        client = self.create_user(Role.CLIENT)
        auth = self.login(client.email, USER_PASSWORD)
        response = self.request(
            "POST", "/api/v1/contracts", auth=auth, body=self._body(CLAUSES)
        )
        self.assertEqual(response.status, 201, response.body)
        contract_id = response.json()["contract"]["id"]

        signed = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/versions/1/sign",
            auth=auth,
            body={},
        )
        self.assertEqual(signed.status, 201, signed.body)
        self.assertEqual(signed.json()["signature"]["signer_role"], "client")


if __name__ == "__main__":
    unittest.main()
