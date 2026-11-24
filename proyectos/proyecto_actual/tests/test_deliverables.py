"""Pruebas del modulo 3: alcance, entregables y aceptacion.

Trazabilidad: F-05, F-06, F-07, RF-06, RF-07, RF-13, RF-14, RN-03, RN-05,
RN-06, DP-04, DP-07.
"""

from __future__ import annotations

import sqlite3
import unittest

from _support import USER_PASSWORD
from test_contracts import ContractTestCase

from contrato_tech.domain.deliverables import can_decide_deliverable
from contrato_tech.domain.identity import Role, User, UserStatus
from datetime import UTC, datetime

DESCRIPTION = "Entrega funcional del primer modulo con pruebas automatizadas."
CRITERIA = [
    "La funcionalidad principal opera segun el alcance acordado.",
    "Las pruebas automatizadas pasan sin errores.",
]
EVIDENCE = "Repositorio con la entrega y registro de pruebas ejecutadas."


class DeliverableTestCase(ContractTestCase):
    """Contrato con miembros cliente, desarrollador y revisor."""

    def setUp(self) -> None:
        super().setUp()
        self.client_user = self.create_user(Role.CLIENT)
        self.developer_user = self.create_user(Role.DEVELOPER)
        self.reviewer_user = self.create_user(Role.REVIEWER)
        self.admin_auth = self.login()
        response = self._create_contract(
            self.admin_auth,
            members=[
                {"user_id": self.client_user.id, "member_role": "client"},
                {"user_id": self.developer_user.id, "member_role": "developer"},
                {"user_id": self.reviewer_user.id, "member_role": "reviewer"},
            ],
        )
        self.contract_id = self._contract_id(response)
        self.client_auth = self.login(self.client_user.email, USER_PASSWORD)
        self.developer_auth = self.login(self.developer_user.email, USER_PASSWORD)
        self.reviewer_auth = self.login(self.reviewer_user.email, USER_PASSWORD)

    # -- utilidades ---------------------------------------------------------

    def _deliverables_path(self) -> str:
        return f"/api/v1/contracts/{self.contract_id}/deliverables"

    def _create_deliverable(
        self,
        *,
        auth=None,
        version: object = 1,
        due_date: object = None,
        criteria: object = None,
        title: str = "Entrega del modulo 1",
    ):
        body = {
            "contract_version_number": version,
            "title": title,
            "description": DESCRIPTION,
            "acceptance_criteria": CRITERIA if criteria is None else criteria,
        }
        if due_date is not None:
            body["due_date"] = due_date
        return self.request(
            "POST", self._deliverables_path(), auth=auth or self.admin_auth, body=body
        )

    def _deliverable_id(self, response) -> str:
        self.assertEqual(response.status, 201, response.body)
        return response.json()["deliverable"]["id"]

    def _submit(
        self,
        deliverable_id: str,
        *,
        auth=None,
        note: object = EVIDENCE,
    ):
        return self.request(
            "POST",
            f"{self._deliverables_path()}/{deliverable_id}/submissions",
            auth=auth or self.developer_auth,
            body={"evidence_note": note},
        )

    def _submission_id(self, response) -> str:
        self.assertEqual(response.status, 201, response.body)
        return response.json()["submission"]["id"]

    def _decide(
        self,
        deliverable_id: str,
        submission_id: str,
        *,
        decision: str,
        observations: object = None,
        auth=None,
    ):
        body: dict[str, object] = {"decision": decision}
        if observations is not None:
            body["observations"] = observations
        return self.request(
            "POST",
            (
                f"{self._deliverables_path()}/{deliverable_id}"
                f"/submissions/{submission_id}/decision"
            ),
            auth=auth or self.client_auth,
            body=body,
        )

    def _get_deliverable(self, deliverable_id: str, *, auth=None):
        return self.request(
            "GET",
            f"{self._deliverables_path()}/{deliverable_id}",
            auth=auth or self.admin_auth,
        )


class DeliverableCreationTest(DeliverableTestCase):
    def test_crea_entregable_pendiente(self) -> None:
        response = self._create_deliverable()
        self.assertEqual(response.status, 201, response.body)
        deliverable = response.json()["deliverable"]
        self.assertEqual(deliverable["status"], "pending")
        self.assertEqual(deliverable["contract_version_number"], 1)
        self.assertEqual(deliverable["acceptance_criteria"], CRITERIA)
        self.assertFalse(deliverable["overdue"])
        self.assertEqual(deliverable["created_by"], self.admin.id)
        self.assertIn(("deliverable_create", "success"), self.audit_actions())

        listing = self.request(
            "GET", self._deliverables_path(), auth=self.reviewer_auth
        )
        self.assertEqual(listing.status, 200)
        self.assertEqual(listing.json()["count"], 1)
        self.assertEqual(listing.json()["deliverables"][0]["id"], deliverable["id"])

    def test_version_inexistente_422(self) -> None:
        self.assert_error(
            self._create_deliverable(version=9), 422, "validation_error"
        )
        self.assert_error(
            self._create_deliverable(version=0), 422, "validation_error"
        )
        self.assert_error(
            self._create_deliverable(version="uno"), 422, "validation_error"
        )

    def test_criterios_invalidos_422(self) -> None:
        cases = [
            [],
            ["ab"],
            ["Criterio valido y suficiente"] * 2,
            [f"Criterio numero {index}" for index in range(21)],
            "no-es-lista",
        ]
        for criteria in cases:
            with self.subTest(criteria=criteria):
                self.assert_error(
                    self._create_deliverable(criteria=criteria),
                    422,
                    "validation_error",
                )

    def test_fecha_de_vencimiento_invalida_422(self) -> None:
        for due_date in ("2026-13-01", "manana", 20260101):
            with self.subTest(due_date=due_date):
                self.assert_error(
                    self._create_deliverable(due_date=due_date),
                    422,
                    "validation_error",
                )

    def test_no_miembro_no_crea_entregable(self) -> None:
        outsider = self.create_user(Role.DEVELOPER)
        outsider_auth = self.login(outsider.email, USER_PASSWORD)
        self.assert_error(
            self._create_deliverable(auth=outsider_auth), 403, "forbidden"
        )
        denials = [
            entry
            for entry in self.audit_entries()
            if entry["action"] == "access_denied"
            and entry["metadata"].get("permission") == "deliverables:create"
        ]
        self.assertEqual(len(denials), 1)
        self.assertEqual(denials[0]["metadata"].get("reason"), "not_member")

    def test_campo_no_permitido_422(self) -> None:
        response = self.request(
            "POST",
            self._deliverables_path(),
            auth=self.admin_auth,
            body={
                "contract_version_number": 1,
                "title": "Entrega",
                "description": DESCRIPTION,
                "acceptance_criteria": CRITERIA,
                "status": "accepted",
            },
        )
        self.assert_error(response, 422, "validation_error")

    def test_contrato_cerrado_bloquea_entregables(self) -> None:
        closed = self.request(
            "PATCH",
            f"/api/v1/contracts/{self.contract_id}",
            auth=self.client_auth,
            body={"status": "closed"},
        )
        self.assertEqual(closed.status, 200, closed.body)
        self.assert_error(
            self._create_deliverable(), 409, "contract_closed"
        )

    def test_entregable_inexistente_404(self) -> None:
        self.assert_error(
            self._get_deliverable("no-existe"), 404, "not_found"
        )


class DeliverableUpdateTest(DeliverableTestCase):
    def test_patch_pendiente_actualiza_criterios_y_titulo(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        response = self.request(
            "PATCH",
            f"{self._deliverables_path()}/{deliverable_id}",
            auth=self.admin_auth,
            body={
                "title": "Entrega del modulo 1 revisada",
                "acceptance_criteria": [
                    "La funcionalidad opera segun el alcance final.",
                    "Las pruebas y la documentacion estan disponibles.",
                ],
            },
        )
        self.assertEqual(response.status, 200, response.body)
        deliverable = response.json()["deliverable"]
        self.assertEqual(deliverable["title"], "Entrega del modulo 1 revisada")
        self.assertEqual(len(deliverable["acceptance_criteria"]), 2)
        self.assertIn(("deliverable_update", "success"), self.audit_actions())

    def test_patch_sin_cambios_422(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        self.assert_error(
            self.request(
                "PATCH",
                f"{self._deliverables_path()}/{deliverable_id}",
                auth=self.admin_auth,
                body={},
            ),
            422,
            "validation_error",
        )

    def test_patch_bloqueado_tras_envio(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        self._submission_id(self._submit(deliverable_id))
        self.assert_error(
            self.request(
                "PATCH",
                f"{self._deliverables_path()}/{deliverable_id}",
                auth=self.admin_auth,
                body={"title": "Cambio tardio del entregable"},
            ),
            409,
            "deliverable_not_pending",
        )


class DeliverableDecisionTest(DeliverableTestCase):
    def test_envio_por_desarrollador_y_aceptacion_por_cliente(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        submission_id = self._submission_id(self._submit(deliverable_id))

        submitted = self._get_deliverable(deliverable_id)
        self.assertEqual(submitted.json()["deliverable"]["status"], "submitted")

        decided = self._decide(
            deliverable_id,
            submission_id,
            decision="accepted",
            observations="Cumple los criterios acordados.",
        )
        self.assertEqual(decided.status, 200, decided.body)
        payload = decided.json()
        self.assertEqual(payload["deliverable"]["status"], "accepted")
        self.assertEqual(payload["submission"]["status"], "accepted")
        self.assertEqual(payload["decision"]["decision"], "accepted")
        self.assertEqual(payload["decision"]["decided_by"], self.client_user.id)

        self.assert_error(
            self._submit(deliverable_id), 409, "deliverable_accepted"
        )
        self.assertIn(("deliverable_submit", "success"), self.audit_actions())
        self.assertIn(("deliverable_accept", "success"), self.audit_actions())

    def test_rechazo_exige_observaciones_y_permite_reenvio(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        submission_id = self._submission_id(self._submit(deliverable_id))

        self.assert_error(
            self._decide(deliverable_id, submission_id, decision="rejected"),
            422,
            "validation_error",
        )
        self.assert_error(
            self._decide(
                deliverable_id,
                submission_id,
                decision="rejected",
                observations="   ",
            ),
            422,
            "validation_error",
        )

        rejected = self._decide(
            deliverable_id,
            submission_id,
            decision="rejected",
            observations="Falta la documentacion de despliegue.",
        )
        self.assertEqual(rejected.status, 200, rejected.body)
        self.assertEqual(rejected.json()["deliverable"]["status"], "rejected")
        self.assertEqual(rejected.json()["submission"]["status"], "rejected")
        self.assertIn(("deliverable_reject", "success"), self.audit_actions())

        resent = self._submit(
            deliverable_id, note="Se agrega la documentacion de despliegue."
        )
        self.assertEqual(resent.status, 201, resent.body)
        self.assertEqual(resent.json()["submission"]["submission_number"], 2)

        history = self.request(
            "GET",
            f"{self._deliverables_path()}/{deliverable_id}/submissions",
            auth=self.reviewer_auth,
        )
        self.assertEqual(history.status, 200)
        submissions = history.json()["submissions"]
        self.assertEqual(len(submissions), 2)
        self.assertEqual(submissions[0]["decision"]["decision"], "rejected")
        self.assertIsNone(submissions[1]["decision"])

    def test_autoaprobacion_bloqueada(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        submission_id = self._submission_id(self._submit(deliverable_id))
        self.assert_error(
            self._decide(
                deliverable_id,
                submission_id,
                decision="accepted",
                auth=self.developer_auth,
            ),
            403,
            "forbidden",
        )
        denials = [
            entry
            for entry in self.audit_entries()
            if entry["action"] == "access_denied"
            and entry["metadata"].get("permission") == "deliverables:decide"
        ]
        self.assertEqual(denials[0]["metadata"].get("reason"), "self_decision")

    def test_funcion_pura_no_permite_autoria_propia(self) -> None:
        client = User(
            id="u-1",
            email="cliente@contrato.test",
            display_name="Cliente",
            role=Role.CLIENT,
            status=UserStatus.ACTIVE,
            failed_attempts=0,
            locked_until=None,
            created_at=datetime(2026, 1, 1, tzinfo=UTC),
            updated_at=datetime(2026, 1, 1, tzinfo=UTC),
            password_hash="x",
            password_salt="x",
            password_iterations=1,
        )
        self.assertTrue(
            can_decide_deliverable(client, is_member=True, is_submitter=False)
        )
        self.assertFalse(
            can_decide_deliverable(client, is_member=True, is_submitter=True)
        )

    def test_cliente_no_envia_entrega(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        self.assert_error(
            self._submit(deliverable_id, auth=self.client_auth),
            403,
            "forbidden",
        )

    def test_envio_duplicado_mientras_espera_decision_409(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        self._submission_id(self._submit(deliverable_id))
        self.assert_error(
            self._submit(deliverable_id), 409, "deliverable_awaiting_decision"
        )

    def test_decision_repetida_409(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        submission_id = self._submission_id(self._submit(deliverable_id))
        self.assertEqual(
            self._decide(
                deliverable_id, submission_id, decision="accepted"
            ).status,
            200,
        )
        self.assert_error(
            self._decide(
                deliverable_id,
                submission_id,
                decision="rejected",
                observations="Intento de segunda decision.",
            ),
            409,
            "submission_already_decided",
        )

    def test_envio_de_otro_entregable_404(self) -> None:
        first = self._deliverable_id(self._create_deliverable())
        second = self._deliverable_id(
            self._create_deliverable(title="Entrega del modulo 2")
        )
        submission_id = self._submission_id(self._submit(first))
        self.assert_error(
            self._decide(second, submission_id, decision="accepted"),
            404,
            "not_found",
        )


class DeliverableOverdueTest(DeliverableTestCase):
    def test_plazo_vencido_sin_decision_no_acepta_por_silencio(self) -> None:
        deliverable_id = self._deliverable_id(
            self._create_deliverable(due_date="2026-03-02")
        )
        submission_id = self._submission_id(self._submit(deliverable_id))

        self.clock.advance(hours=48)
        client_auth = self.login(self.client_user.email, USER_PASSWORD)
        current = self._get_deliverable(deliverable_id, auth=client_auth)
        self.assertEqual(current.status, 200, current.body)
        deliverable = current.json()["deliverable"]
        self.assertEqual(deliverable["status"], "submitted")
        self.assertTrue(deliverable["overdue"])

        history = self.request(
            "GET",
            f"{self._deliverables_path()}/{deliverable_id}/submissions",
            auth=client_auth,
        )
        self.assertEqual(history.json()["submissions"][0]["status"], "submitted")
        self.assertIsNone(history.json()["submissions"][0]["decision"])

        # La decision humana sigue siendo posible despues del plazo.
        decided = self._decide(
            deliverable_id,
            submission_id,
            decision="accepted",
            auth=client_auth,
        )
        self.assertEqual(decided.status, 200, decided.body)
        self.assertEqual(decided.json()["deliverable"]["overdue"], False)


class DeliverableImmutabilityTest(DeliverableTestCase):
    def test_envios_y_decisiones_no_se_alteran_ni_borran(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        submission_id = self._submission_id(self._submit(deliverable_id))
        decided = self._decide(
            deliverable_id, submission_id, decision="accepted"
        )
        decision_id = decided.json()["decision"]["id"]

        with self.app.database.connect() as connection:
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "UPDATE deliverable_submissions SET evidence_note = 'alterado'"
                    " WHERE id = ?",
                    (submission_id,),
                )
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "DELETE FROM deliverable_submissions WHERE id = ?",
                    (submission_id,),
                )
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "DELETE FROM deliverables WHERE id = ?", (deliverable_id,)
                )
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "UPDATE deliverable_decisions SET decision = 'rejected'"
                    " WHERE id = ?",
                    (decision_id,),
                )
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "DELETE FROM deliverable_decisions WHERE id = ?",
                    (decision_id,),
                )
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "UPDATE deliverables SET title = 'alterado' WHERE id = ?",
                    (deliverable_id,),
                )
            row = connection.execute(
                "SELECT evidence_note FROM deliverable_submissions WHERE id = ?",
                (submission_id,),
            ).fetchone()
        self.assertEqual(row["evidence_note"], EVIDENCE)


class DeliverablePermissionTest(DeliverableTestCase):
    def test_revisor_miembro_solo_lectura(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        self.assertEqual(
            self._get_deliverable(deliverable_id, auth=self.reviewer_auth).status,
            200,
        )
        self.assert_error(
            self._create_deliverable(auth=self.reviewer_auth), 403, "forbidden"
        )

    def test_administrador_lee_sin_ser_miembro(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        self.assertEqual(
            self._get_deliverable(deliverable_id, auth=self.admin_auth).status, 200
        )


class DeliverableCsrfTest(DeliverableTestCase):
    def test_escrituras_exigen_csrf(self) -> None:
        deliverable_id = self._deliverable_id(self._create_deliverable())
        self.assert_error(
            self.request(
                "POST",
                self._deliverables_path(),
                auth=self.admin_auth,
                body={
                    "contract_version_number": 1,
                    "title": "Entrega sin CSRF",
                    "description": DESCRIPTION,
                    "acceptance_criteria": CRITERIA,
                },
                csrf=False,
            ),
            403,
            "csrf_invalid",
        )
        self.assert_error(
            self.request(
                "PATCH",
                f"{self._deliverables_path()}/{deliverable_id}",
                auth=self.admin_auth,
                body={"title": "Cambio sin CSRF"},
                csrf=False,
            ),
            403,
            "csrf_invalid",
        )
        self.assert_error(
            self.request(
                "POST",
                f"{self._deliverables_path()}/{deliverable_id}/submissions",
                auth=self.developer_auth,
                body={"evidence_note": EVIDENCE},
                csrf=False,
            ),
            403,
            "csrf_invalid",
        )
        submission_id = self._submission_id(self._submit(deliverable_id))
        self.assert_error(
            self.request(
                "POST",
                (
                    f"{self._deliverables_path()}/{deliverable_id}"
                    f"/submissions/{submission_id}/decision"
                ),
                auth=self.client_auth,
                body={"decision": "accepted"},
                csrf=False,
            ),
            403,
            "csrf_invalid",
        )

    def test_sin_sesion_401(self) -> None:
        self.assert_error(
            self.request("GET", self._deliverables_path()), 401, "unauthenticated"
        )


if __name__ == "__main__":
    unittest.main()
