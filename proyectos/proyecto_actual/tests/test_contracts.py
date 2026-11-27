"""Pruebas del modulo 2: expediente y versiones (F-03, F-04, RF-03 a RF-05).

Cubre alta con partes y version 1, aislamiento por membresia, inmutabilidad,
activacion, correlativo anual, auditoria, permisos y CSRF.
"""

from __future__ import annotations

import sqlite3
import unittest
from datetime import UTC, datetime

from _support import USER_PASSWORD, AppTestCase
from contrato_tech.domain.identity import ConflictError, Role
from contrato_tech.infrastructure.repositories import AuditRepository

PARTIES = [
    {
        "party_type": "client",
        "legal_name": "Cliente Demo S.A.S.",
        "tax_id": "900123456-7",
        "representative": "Ana Cliente",
        "email": "ana@cliente.test",
    },
    {
        "party_type": "developer",
        "legal_name": "Dev Studio S.A.S.",
        "tax_id": "901765432-1",
        "representative": "Luis Dev",
        "email": "luis@dev.test",
    },
]
CONTENT = {
    "sections": [{"key": "objeto", "text": "Desarrollo de una aplicacion web a medida."}],
    "payment_terms": "50% al inicio y 50% contra aceptacion.",
}
SCOPE = "Desarrollo y entrega de una aplicacion web con soporte inicial."


class ContractTestCase(AppTestCase):
    """Utilidades comunes del modulo 2."""

    def _create_contract(self, auth, *, title="Contrato de desarrollo", members=None):
        body = {
            "title": title,
            "scope_summary": SCOPE,
            "content": CONTENT,
            "parties": PARTIES,
        }
        if members is not None:
            body["members"] = members
        return self.request("POST", "/api/v1/contracts", auth=auth, body=body)

    def _contract_id(self, response) -> str:
        self.assertEqual(response.status, 201, response.body)
        return response.json()["contract"]["id"]

    def _client_with_contract(self, *, role=Role.CLIENT, members=None):
        user = self.create_user(role)
        auth = self.login(user.email, USER_PASSWORD)
        response = self._create_contract(auth, members=members)
        return user, auth, response

    def _version_events(self, contract_id: str) -> list[tuple[str, int]]:
        with self.app.database.connect() as connection:
            rows = connection.execute(
                "SELECT event_type, version_number FROM contract_version_events"
                " WHERE contract_id = ? ORDER BY id",
                (contract_id,),
            ).fetchall()
        return [(row["event_type"], row["version_number"]) for row in rows]


class ContractCreationTest(ContractTestCase):
    def test_crea_contrato_con_partes_y_version_borrador(self) -> None:
        developer = self.create_user(Role.DEVELOPER)
        client, auth, response = self._client_with_contract(
            members=[{"user_id": developer.id, "member_role": "developer"}]
        )
        contract = response.json()["contract"]
        self.assertEqual(contract["code"], "CT-2026-0001")
        self.assertEqual(contract["status"], "draft")
        self.assertEqual(contract["current_version_number"], 0)
        self.assertFalse(contract["has_active_version"])
        self.assertEqual(len(contract["parties"]), 2)
        # El creador AC-02 entra como miembro cliente; el desarrollador se indica.
        member_ids = {member["user_id"]: member["member_role"] for member in contract["members"]}
        self.assertEqual(member_ids, {client.id: "client", developer.id: "developer"})
        self.assertEqual(contract["created_by"], client.id)

        versions = self.request(
            "GET", f"/api/v1/contracts/{contract['id']}/versions", auth=auth
        )
        self.assertEqual(versions.status, 200)
        payload = versions.json()["versions"]
        self.assertEqual(len(payload), 1)
        self.assertEqual(payload[0]["version_number"], 1)
        self.assertEqual(payload[0]["content"], CONTENT)
        self.assertEqual(payload[0]["title"], "Contrato de desarrollo")
        self.assertEqual(payload[0]["created_by"], client.id)
        self.assertTrue(payload[0]["change_reason"])
        self.assertEqual(self._version_events(contract["id"]), [("created", 1)])

        self.assertIn(("contract_create", "success"), self.audit_actions())
        with self.app.database.connect() as connection:
            self.assertTrue(AuditRepository().verify_chain(connection))

    def test_codigo_correlativo_por_anio(self) -> None:
        auth = self.login()
        first = self._create_contract(auth)
        second = self._create_contract(auth, title="Segundo contrato")
        self.assertEqual(first.json()["contract"]["code"], "CT-2026-0001")
        self.assertEqual(second.json()["contract"]["code"], "CT-2026-0002")

        self.clock.set(datetime(2027, 1, 15, 9, 0, tzinfo=UTC))
        auth = self.login()  # la sesion anterior expiro con el salto de reloj
        third = self._create_contract(auth, title="Contrato del anio siguiente")
        self.assertEqual(third.json()["contract"]["code"], "CT-2027-0001")

    def test_validaciones_del_alta(self) -> None:
        auth = self.login()
        base = {
            "title": "Contrato valido",
            "scope_summary": SCOPE,
            "content": CONTENT,
            "parties": PARTIES,
        }
        cases = [
            {"title": "ab"},
            {"scope_summary": "corto"},
            {"content": "no-es-objeto"},
            {"parties": []},
            {"parties": [PARTIES[0]]},
            {
                "parties": [
                    PARTIES[0],
                    {**PARTIES[1], "party_type": "client"},
                ]
            },
            {"parties": [PARTIES[0], {**PARTIES[1], "email": "sin-arroba"}]},
            {"members": [{"user_id": "no-existe", "member_role": "developer"}]},
            {"members": [{"user_id": self.admin.id, "member_role": "inventado"}]},
        ]
        for change in cases:
            with self.subTest(change=change):
                body = dict(base)
                body.update(change)
                response = self.request("POST", "/api/v1/contracts", auth=auth, body=body)
                self.assert_error(response, 422, "validation_error")

    def test_campo_no_permitido_422(self) -> None:
        auth = self.login()
        response = self.request(
            "POST",
            "/api/v1/contracts",
            auth=auth,
            body={
                "title": "Contrato",
                "scope_summary": SCOPE,
                "content": CONTENT,
                "parties": PARTIES,
                "status": "active",
            },
        )
        self.assert_error(response, 422, "validation_error")

    def test_contrato_inexistente_404(self) -> None:
        auth = self.login()
        self.assert_error(
            self.request("GET", "/api/v1/contracts/no-existe", auth=auth),
            404,
            "not_found",
        )


class ContractIsolationTest(ContractTestCase):
    def test_cliente_no_ve_ni_accede_al_contrato_de_otro(self) -> None:
        _, _, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]

        other = self.create_user(Role.CLIENT)
        other_auth = self.login(other.email, USER_PASSWORD)

        listing = self.request("GET", "/api/v1/contracts", auth=other_auth)
        self.assertEqual(listing.status, 200)
        self.assertEqual(listing.json()["contracts"], [])
        self.assertEqual(listing.json()["total"], 0)

        self.assert_error(
            self.request("GET", f"/api/v1/contracts/{contract_id}", auth=other_auth),
            403,
            "forbidden",
        )
        self.assert_error(
            self.request(
                "GET", f"/api/v1/contracts/{contract_id}/versions", auth=other_auth
            ),
            403,
            "forbidden",
        )
        self.assert_error(
            self.request(
                "GET", f"/api/v1/contracts/{contract_id}/versions/1", auth=other_auth
            ),
            403,
            "forbidden",
        )
        self.assert_error(
            self.request(
                "PATCH",
                f"/api/v1/contracts/{contract_id}",
                auth=other_auth,
                body={"title": "Intento ajeno"},
            ),
            403,
            "forbidden",
        )
        self.assert_error(
            self.request(
                "POST",
                f"/api/v1/contracts/{contract_id}/versions",
                auth=other_auth,
                body={"change_reason": "Intento de version ajena"},
            ),
            403,
            "forbidden",
        )
        denials = [
            entry
            for entry in self.audit_entries()
            if entry["action"] == "access_denied"
            and entry["metadata"].get("reason") == "not_member"
        ]
        self.assertGreaterEqual(len(denials), 4)

    def test_administrador_ve_todos(self) -> None:
        self._client_with_contract()
        self._client_with_contract()
        admin_auth = self.login()
        listing = self.request("GET", "/api/v1/contracts", auth=admin_auth)
        self.assertEqual(listing.status, 200)
        self.assertEqual(listing.json()["total"], 2)
        contract_id = listing.json()["contracts"][0]["id"]
        self.assertEqual(
            self.request("GET", f"/api/v1/contracts/{contract_id}", auth=admin_auth).status,
            200,
        )
        # AC-01 puede editar metadatos sin ser miembro.
        patched = self.request(
            "PATCH",
            f"/api/v1/contracts/{contract_id}",
            auth=admin_auth,
            body={"title": "Titulo ajustado por administracion"},
        )
        self.assertEqual(patched.status, 200, patched.body)

    def test_revisor_miembro_solo_lectura(self) -> None:
        reviewer = self.create_user(Role.REVIEWER)
        _, _, response = self._client_with_contract(
            members=[{"user_id": reviewer.id, "member_role": "reviewer"}]
        )
        contract_id = response.json()["contract"]["id"]
        reviewer_auth = self.login(reviewer.email, USER_PASSWORD)

        self.assertEqual(
            self.request(
                "GET", f"/api/v1/contracts/{contract_id}", auth=reviewer_auth
            ).status,
            200,
        )
        self.assert_error(
            self.request(
                "PATCH",
                f"/api/v1/contracts/{contract_id}",
                auth=reviewer_auth,
                body={"title": "Cambio del revisor"},
            ),
            403,
            "forbidden",
        )
        self.assert_error(
            self.request(
                "POST",
                f"/api/v1/contracts/{contract_id}/versions",
                auth=reviewer_auth,
                body={"change_reason": "Version del revisor"},
            ),
            403,
            "forbidden",
        )

    def test_listado_paginado(self) -> None:
        auth = self.login()
        for index in range(3):
            self._create_contract(auth, title=f"Contrato {index}")
        page = self.request(
            "GET", "/api/v1/contracts", auth=auth, query={"limit": "2", "offset": "0"}
        )
        self.assertEqual(page.status, 200)
        self.assertEqual(page.json()["count"], 2)
        self.assertEqual(page.json()["total"], 3)
        self.assert_error(
            self.request("GET", "/api/v1/contracts", auth=auth, query={"limit": "0"}),
            422,
            "validation_error",
        )


class ContractVersionTest(ContractTestCase):
    def test_nueva_version_copia_contenido_y_exige_motivo(self) -> None:
        _, auth, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]

        self.assert_error(
            self.request(
                "POST", f"/api/v1/contracts/{contract_id}/versions", auth=auth, body={}
            ),
            422,
            "validation_error",
        )
        self.assert_error(
            self.request(
                "POST",
                f"/api/v1/contracts/{contract_id}/versions",
                auth=auth,
                body={"change_reason": "corto"},
            ),
            422,
            "validation_error",
        )

        created = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/versions",
            auth=auth,
            body={"change_reason": "Ajuste del alcance acordado con el cliente."},
        )
        self.assertEqual(created.status, 201, created.body)
        version = created.json()["version"]
        self.assertEqual(version["version_number"], 2)
        self.assertEqual(version["content"], CONTENT)
        self.assertEqual(version["title"], "Contrato de desarrollo")
        self.assertEqual(
            version["change_reason"], "Ajuste del alcance acordado con el cliente."
        )
        self.assertIn(("contract_version_create", "success"), self.audit_actions())
        self.assertIn(("created", 2), self._version_events(contract_id))

    def test_activacion_supersede_la_anterior(self) -> None:
        _, auth, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]
        self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/versions",
            auth=auth,
            body={"change_reason": "Segunda version con ajustes de alcance."},
        )

        first = self.request(
            "POST", f"/api/v1/contracts/{contract_id}/versions/1/activate", auth=auth
        )
        self.assertEqual(first.status, 200, first.body)
        contract = first.json()["contract"]
        self.assertEqual(contract["current_version_number"], 1)
        self.assertEqual(contract["status"], "active")

        second = self.request(
            "POST", f"/api/v1/contracts/{contract_id}/versions/2/activate", auth=auth
        )
        self.assertEqual(second.status, 200, second.body)
        self.assertEqual(second.json()["contract"]["current_version_number"], 2)

        events = self._version_events(contract_id)
        self.assertEqual(
            events,
            [
                ("created", 1),
                ("created", 2),
                ("activated", 1),
                ("superseded", 1),
                ("activated", 2),
            ],
        )
        # Solo una version vigente: la anterior quedo superseded.
        self.assertEqual(events.count(("activated", 2)), 1)
        self.assertIn(("superseded", 1), events)
        self.assertIn(("contract_version_activate", "success"), self.audit_actions())

    def test_activar_version_inexistente_404(self) -> None:
        _, auth, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]
        self.assert_error(
            self.request(
                "POST", f"/api/v1/contracts/{contract_id}/versions/9/activate", auth=auth
            ),
            404,
            "not_found",
        )
        self.assert_error(
            self.request(
                "GET", f"/api/v1/contracts/{contract_id}/versions/9", auth=auth
            ),
            404,
            "not_found",
        )

    def test_activar_dos_veces_409(self) -> None:
        _, auth, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]
        self.assertEqual(
            self.request(
                "POST", f"/api/v1/contracts/{contract_id}/versions/1/activate", auth=auth
            ).status,
            200,
        )
        self.assert_error(
            self.request(
                "POST", f"/api/v1/contracts/{contract_id}/versions/1/activate", auth=auth
            ),
            409,
            "version_already_active",
        )

    def test_conflicto_de_activacion_concurrente(self) -> None:
        """VP2-01: si la version vigente cambio, la activacion no sobrescribe."""
        from contrato_tech.domain.contracts import ContractStatus
        from contrato_tech.infrastructure.contract_repositories import (
            ContractRepository,
        )

        _, _, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]
        with self.app.database.connect() as connection:
            with self.assertRaises(ConflictError) as ctx:
                ContractRepository().set_current_version(
                    connection,
                    contract_id,
                    version_number=1,
                    status=ContractStatus.ACTIVE,
                    updated_at=self.clock(),
                    expected_version_number=1,  # la real es 0: otro gano la carrera
                )
        self.assertEqual(ctx.exception.status, 409)
        self.assertEqual(ctx.exception.code, "activation_conflict")
        with self.app.database.connect() as connection:
            row = connection.execute(
                "SELECT current_version_number FROM contracts WHERE id = ?",
                (contract_id,),
            ).fetchone()
        self.assertEqual(row["current_version_number"], 0)

    def test_versiones_son_inmutables(self) -> None:
        _, auth, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]
        self.assertEqual(
            self.request(
                "POST", f"/api/v1/contracts/{contract_id}/versions/1/activate", auth=auth
            ).status,
            200,
        )
        with self.app.database.connect() as connection:
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "UPDATE contract_versions SET title = 'alterado' WHERE contract_id = ?",
                    (contract_id,),
                )
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "DELETE FROM contract_versions WHERE contract_id = ?", (contract_id,)
                )
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute("DELETE FROM contracts WHERE id = ?", (contract_id,))
            row = connection.execute(
                "SELECT title FROM contract_versions WHERE contract_id = ?",
                (contract_id,),
            ).fetchone()
        self.assertEqual(row["title"], "Contrato de desarrollo")


class ContractMetadataTest(ContractTestCase):
    def test_patch_titulo_y_cierre(self) -> None:
        _, auth, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]

        patched = self.request(
            "PATCH",
            f"/api/v1/contracts/{contract_id}",
            auth=auth,
            body={"title": "Contrato de desarrollo web"},
        )
        self.assertEqual(patched.status, 200, patched.body)
        self.assertEqual(patched.json()["contract"]["title"], "Contrato de desarrollo web")

        closed = self.request(
            "PATCH",
            f"/api/v1/contracts/{contract_id}",
            auth=auth,
            body={"status": "closed"},
        )
        self.assertEqual(closed.status, 200)
        self.assertEqual(closed.json()["contract"]["status"], "closed")
        self.assertIn(("contract_update", "success"), self.audit_actions())

        self.assert_error(
            self.request(
                "POST",
                f"/api/v1/contracts/{contract_id}/versions",
                auth=auth,
                body={"change_reason": "Version posterior al cierre."},
            ),
            409,
            "contract_closed",
        )
        self.assert_error(
            self.request(
                "PATCH",
                f"/api/v1/contracts/{contract_id}",
                auth=auth,
                body={"title": "Reapertura encubierta"},
            ),
            409,
            "contract_closed",
        )

    def test_patch_sin_cambios_422(self) -> None:
        _, auth, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]
        self.assert_error(
            self.request("PATCH", f"/api/v1/contracts/{contract_id}", auth=auth, body={}),
            422,
            "validation_error",
        )

    def test_estado_active_solo_por_activacion(self) -> None:
        _, auth, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]
        self.assert_error(
            self.request(
                "PATCH",
                f"/api/v1/contracts/{contract_id}",
                auth=auth,
                body={"status": "active"},
            ),
            409,
            "activation_required",
        )


class ContractPermissionTest(ContractTestCase):
    def test_desarrollador_miembro_crea_version_pero_no_edita_metadatos(self) -> None:
        developer = self.create_user(Role.DEVELOPER)
        _, _, response = self._client_with_contract(
            members=[{"user_id": developer.id, "member_role": "developer"}]
        )
        contract_id = response.json()["contract"]["id"]
        developer_auth = self.login(developer.email, USER_PASSWORD)

        created = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/versions",
            auth=developer_auth,
            body={"change_reason": "Aporte tecnico del desarrollador."},
        )
        self.assertEqual(created.status, 201, created.body)

        self.assert_error(
            self.request(
                "PATCH",
                f"/api/v1/contracts/{contract_id}",
                auth=developer_auth,
                body={"title": "Titulo del desarrollador"},
            ),
            403,
            "forbidden",
        )

    def test_desarrollador_no_miembro_no_crea_version(self) -> None:
        _, _, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]
        outsider = self.create_user(Role.DEVELOPER)
        outsider_auth = self.login(outsider.email, USER_PASSWORD)
        self.assert_error(
            self.request(
                "POST",
                f"/api/v1/contracts/{contract_id}/versions",
                auth=outsider_auth,
                body={"change_reason": "Version de un tercero ajeno."},
            ),
            403,
            "forbidden",
        )

    def test_revisor_no_crea_contratos(self) -> None:
        user = self.create_user(Role.REVIEWER)
        auth = self.login(user.email, USER_PASSWORD)
        self.assert_error(self._create_contract(auth), 403, "forbidden")
        self.assertIn(("access_denied", "denied"), self.audit_actions())

    def test_desarrollador_crea_contrato(self) -> None:
        """Decision del usuario (22/11/2026): AC-03 puede crear contratos."""
        user = self.create_user(Role.DEVELOPER)
        auth = self.login(user.email, USER_PASSWORD)
        response = self._create_contract(auth)
        self.assertEqual(response.status, 201, response.body)
        contract = response.json()["contract"]
        self.assertEqual(contract["created_by"], user.id)
        self.assertEqual(contract["status"], "draft")
        self.assertEqual(contract["current_version_number"], 0)
        member_ids = {
            member["user_id"]: member["member_role"]
            for member in contract["members"]
        }
        self.assertEqual(member_ids, {user.id: "developer"})


class ContractCsrfTest(ContractTestCase):
    def test_escrituras_exigen_csrf(self) -> None:
        _, auth, response = self._client_with_contract()
        contract_id = response.json()["contract"]["id"]
        body = {
            "title": "Contrato sin CSRF",
            "scope_summary": SCOPE,
            "content": CONTENT,
            "parties": PARTIES,
        }
        self.assert_error(
            self.request("POST", "/api/v1/contracts", auth=auth, body=body, csrf=False),
            403,
            "csrf_invalid",
        )
        self.assert_error(
            self.request(
                "PATCH",
                f"/api/v1/contracts/{contract_id}",
                auth=auth,
                body={"title": "Sin CSRF"},
                csrf=False,
            ),
            403,
            "csrf_invalid",
        )
        self.assert_error(
            self.request(
                "POST",
                f"/api/v1/contracts/{contract_id}/versions",
                auth=auth,
                body={"change_reason": "Version sin CSRF."},
                csrf=False,
            ),
            403,
            "csrf_invalid",
        )
        self.assert_error(
            self.request(
                "POST",
                f"/api/v1/contracts/{contract_id}/versions/1/activate",
                auth=auth,
                csrf=False,
            ),
            403,
            "csrf_invalid",
        )

    def test_sin_sesion_401(self) -> None:
        self.assert_error(
            self.request("GET", "/api/v1/contracts"), 401, "unauthenticated"
        )
        self.assert_error(
            self.request(
                "POST",
                "/api/v1/contracts",
                body={
                    "title": "Contrato",
                    "scope_summary": SCOPE,
                    "content": CONTENT,
                    "parties": PARTIES,
                },
            ),
            401,
            "unauthenticated",
        )


class ContractClausesAndDeleteTest(ContractTestCase):
    def test_catalogo_clausulas_requiere_sesion(self) -> None:
        self.assert_error(
            self.request("GET", "/api/v1/contracts/clauses"), 401, "unauthenticated"
        )
        auth = self.login()
        response = self.request("GET", "/api/v1/contracts/clauses", auth=auth)
        self.assertEqual(response.status, 200)
        keys = {item["key"] for item in response.json()["clauses"]}
        self.assertIn("propiedad_intelectual", keys)
        self.assertIn("pagos", keys)
        self.assertIn("garantias", keys)

    def test_eliminar_borrador_y_proteger_activo(self) -> None:
        auth = self.login()
        draft = self._create_contract(auth).json()["contract"]
        contract_id = draft["id"]

        deleted = self.request(
            "DELETE", f"/api/v1/contracts/{contract_id}", auth=auth
        )
        self.assertEqual(deleted.status, 200)
        self.assertEqual(deleted.json()["status"], "deleted")
        self.assert_error(
            self.request("GET", f"/api/v1/contracts/{contract_id}", auth=auth),
            404,
            "not_found",
        )

        active = self._create_contract(auth).json()["contract"]
        active_id = active["id"]
        activated = self.request(
            "POST", f"/api/v1/contracts/{active_id}/versions/1/activate", auth=auth
        )
        self.assertEqual(activated.status, 200)
        self.assert_error(
            self.request("DELETE", f"/api/v1/contracts/{active_id}", auth=auth),
            409,
            "contract_not_draft",
        )


if __name__ == "__main__":
    unittest.main()
