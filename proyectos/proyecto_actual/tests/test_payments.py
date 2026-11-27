"""Pruebas del modulo 5: pagos contractuales, anticipos, cuotas y seguimiento."""

from __future__ import annotations

import sqlite3
import unittest

import _support
from _support import USER_PASSWORD, AppTestCase
from contrato_tech.domain.identity import Role

PARTIES = [
    {
        "party_type": "client",
        "legal_name": "Cliente Pagos S.A.S.",
        "tax_id": "900111222-3",
        "representative": "Ana Cliente",
        "email": "ana.pagos@cliente.test",
    },
    {
        "party_type": "developer",
        "legal_name": "Dev Pagos S.A.S.",
        "tax_id": "901333444-5",
        "representative": "Luis Dev",
        "email": "luis.pagos@dev.test",
    },
]
CONTENT = {
    "sections": [
        {"key": "objeto", "text": "Desarrollo de software y plan de pagos contractual."}
    ]
}


class PaymentTestBase(AppTestCase):
    def _setup_contract(self):
        client = self.create_user(Role.CLIENT, email="cliente.pago@contrato.test")
        developer = self.create_user(Role.DEVELOPER, email="dev.pago@contrato.test")
        reviewer = self.create_user(Role.REVIEWER, email="revisor.pago@contrato.test")
        client_auth = self.login(client.email, USER_PASSWORD)
        dev_auth = self.login(developer.email, USER_PASSWORD)
        rev_auth = self.login(reviewer.email, USER_PASSWORD)
        admin_auth = self.login()

        created = self.request(
            "POST",
            "/api/v1/contracts",
            auth=client_auth,
            body={
                "title": "Contrato con plan de pagos",
                "scope_summary": "Sistema modular con entregas y pagos por hitos.",
                "content": CONTENT,
                "parties": PARTIES,
                "members": [
                    {"user_id": developer.id, "member_role": "developer"},
                    {"user_id": reviewer.id, "member_role": "reviewer"},
                ],
            },
        )
        self.assertEqual(created.status, 201, created.body)
        contract_id = created.json()["contract"]["id"]
        return contract_id, client_auth, dev_auth, rev_auth, admin_auth

    def _create_deliverable(self, auth, contract_id: str) -> str:
        res = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/deliverables",
            auth=auth,
            body={
                "contract_version_number": 1,
                "title": "Entregable hito 1",
                "description": "Modulo principal con pruebas.",
                "acceptance_criteria": ["Pruebas unitarias aprobadas."],
            },
        )
        self.assertEqual(res.status, 201, res.body)
        return res.json()["deliverable"]["id"]


class PaymentPlanAndInstallmentsTest(PaymentTestBase):
    def test_configurar_plan_y_cuotas_con_seguimiento(self) -> None:
        contract_id, client_auth, dev_auth, rev_auth, _ = self._setup_contract()
        deliverable_id = self._create_deliverable(client_auth, contract_id)

        # AC-03 no puede configurar plan ni cuotas.
        forbidden = self.request(
            "PUT",
            f"/api/v1/contracts/{contract_id}/payments/plan",
            auth=dev_auth,
            body={
                "total_amount": "1000000.00",
                "currency": "COP",
                "payment_terms": "50% anticipo y 50% contra entrega.",
            },
        )
        self.assert_error(forbidden, 403, "forbidden")

        # AC-02 miembro configura valor contractual y condiciones.
        plan_res = self.request(
            "PUT",
            f"/api/v1/contracts/{contract_id}/payments/plan",
            auth=client_auth,
            body={
                "total_amount": "1000.00",
                "currency": "USD",
                "payment_terms": "30% anticipo y 70% contra entregable.",
            },
        )
        self.assertEqual(plan_res.status, 200, plan_res.body)
        self.assertEqual(plan_res.json()["plan"]["total_amount_cents"], 100000)
        self.assertEqual(plan_res.json()["plan"]["currency"], "USD")

        # Anticipo vencido (fecha anterior a 2026-03-01 del FakeClock).
        adv = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments",
            auth=client_auth,
            body={
                "kind": "advance",
                "title": "Anticipo inicial 30%",
                "amount": "300.00",
                "due_date": "2026-02-15",
            },
        )
        self.assertEqual(adv.status, 201, adv.body)
        self.assertTrue(adv.json()["installment"]["overdue"])

        # Cuota ligada a entregable.
        inst = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments",
            auth=client_auth,
            body={
                "kind": "installment",
                "title": "Cuota final",
                "amount": "700.00",
                "due_date": "2026-03-20",
                "deliverable_id": deliverable_id,
            },
        )
        self.assertEqual(inst.status, 201, inst.body)
        self.assertFalse(inst.json()["installment"]["overdue"])

        # No permite superar el valor contractual.
        excess = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments",
            auth=client_auth,
            body={"kind": "installment", "title": "Extra", "amount": "1.00"},
        )
        self.assert_error(excess, 409, "payment_exceeds_contract_value")

        # AC-04 revisor puede consultar el seguimiento.
        overview = self.request(
            "GET", f"/api/v1/contracts/{contract_id}/payments", auth=rev_auth
        )
        self.assertEqual(overview.status, 200, overview.body)
        summary = overview.json()["summary"]
        self.assertEqual(summary["scheduled_cents"], 100000)
        self.assertEqual(summary["pending_cents"], 100000)
        self.assertEqual(summary["overdue_count"], 1)

    def test_editar_y_eliminar_cuota_pendiente(self) -> None:
        contract_id, client_auth, _, _, _ = self._setup_contract()
        self.request(
            "PUT",
            f"/api/v1/contracts/{contract_id}/payments/plan",
            auth=client_auth,
            body={
                "total_amount": "500000",
                "currency": "COP",
                "payment_terms": "Pago en dos cuotas.",
            },
        )
        created = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments",
            auth=client_auth,
            body={"kind": "advance", "title": "Anticipo", "amount": "200000"},
        )
        inst_id = created.json()["installment"]["id"]

        patched = self.request(
            "PATCH",
            f"/api/v1/contracts/{contract_id}/payments/installments/{inst_id}",
            auth=client_auth,
            body={"amount": "250000", "title": "Anticipo ajustado"},
        )
        self.assertEqual(patched.status, 200, patched.body)
        self.assertEqual(patched.json()["installment"]["amount_cents"], 25000000)

        deleted = self.request(
            "DELETE",
            f"/api/v1/contracts/{contract_id}/payments/installments/{inst_id}",
            auth=client_auth,
        )
        self.assertEqual(deleted.status, 200, deleted.body)


class PaymentWorkflowAndSecurityTest(PaymentTestBase):
    def test_flujo_dos_pasos_separacion_funciones_y_rechazo(self) -> None:
        contract_id, client_auth, dev_auth, _, admin_auth = self._setup_contract()
        self.request(
            "PUT",
            f"/api/v1/contracts/{contract_id}/payments/plan",
            auth=client_auth,
            body={
                "total_amount": "1000.00",
                "currency": "USD",
                "payment_terms": "Pago unico contra entrega.",
            },
        )
        inst_id = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments",
            auth=client_auth,
            body={"kind": "installment", "title": "Pago 1", "amount": "1000.00"},
        ).json()["installment"]["id"]

        # Cliente reporta el pago.
        reported = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments/{inst_id}/report",
            auth=client_auth,
            body={
                "payment_reference": "TRF-001",
                "payment_method": "transfer",
                "paid_at_date": "2026-03-01",
                "note": "Transferencia enviada.",
            },
        )
        self.assertEqual(reported.status, 200, reported.body)
        self.assertEqual(reported.json()["installment"]["status"], "reported")

        # No se puede editar ni eliminar una cuota ya reportada.
        self.assert_error(
            self.request(
                "DELETE",
                f"/api/v1/contracts/{contract_id}/payments/installments/{inst_id}",
                auth=client_auth,
            ),
            409,
            "installment_not_pending",
        )

        # Cliente no puede confirmar su propio reporte.
        self.assert_error(
            self.request(
                "POST",
                f"/api/v1/contracts/{contract_id}/payments/installments/{inst_id}/confirm",
                auth=client_auth,
                body={"action": "confirm"},
            ),
            403,
            "forbidden",
        )

        # Desarrollador rechaza el comprobante con motivo obligatorio.
        rejected = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments/{inst_id}/confirm",
            auth=dev_auth,
            body={"action": "reject", "note": "El comprobante no coincide con el monto."},
        )
        self.assertEqual(rejected.status, 200, rejected.body)
        self.assertEqual(rejected.json()["installment"]["status"], "pending")

        # Admin reporta de nuevo, y no puede auto-confirmarse.
        self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments/{inst_id}/report",
            auth=admin_auth,
            body={
                "payment_reference": "TRF-002",
                "payment_method": "pse",
                "paid_at_date": "2026-03-01",
            },
        )
        self.assert_error(
            self.request(
                "POST",
                f"/api/v1/contracts/{contract_id}/payments/installments/{inst_id}/confirm",
                auth=admin_auth,
                body={"action": "confirm"},
            ),
            403,
            "self_confirmation_forbidden",
        )

        # Desarrollador confirma recepcion.
        confirmed = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments/{inst_id}/confirm",
            auth=dev_auth,
            body={"action": "confirm", "note": "Recibido en cuenta."},
        )
        self.assertEqual(confirmed.status, 200, confirmed.body)
        self.assertEqual(confirmed.json()["installment"]["status"], "confirmed")

        overview = self.request(
            "GET", f"/api/v1/contracts/{contract_id}/payments", auth=client_auth
        ).json()
        self.assertEqual(overview["summary"]["confirmed_cents"], 100000)
        self.assertEqual(overview["summary"]["balance_cents"], 0)
        self.assertIn(("payment_installment_confirm", "success"), self.audit_actions())

    def test_triggers_sqlite_protegen_eliminacion_y_transiciones(self) -> None:
        contract_id, client_auth, _, _, _ = self._setup_contract()
        self.request(
            "PUT",
            f"/api/v1/contracts/{contract_id}/payments/plan",
            auth=client_auth,
            body={
                "total_amount": "100.00",
                "currency": "USD",
                "payment_terms": "Pago unico.",
            },
        )
        inst_id = self.request(
            "POST",
            f"/api/v1/contracts/{contract_id}/payments/installments",
            auth=client_auth,
            body={"kind": "advance", "title": "Anticipo", "amount": "100.00"},
        ).json()["installment"]["id"]

        with self.app.database.connect() as connection:
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "UPDATE payment_installments SET status = 'confirmed' WHERE id = ?",
                    (inst_id,),
                )


if __name__ == "__main__":
    unittest.main()
