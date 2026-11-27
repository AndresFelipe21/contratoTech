"""Pruebas del modulo 6: garantias, condiciones de soporte, defectos y correcciones."""

from __future__ import annotations

import sqlite3
import unittest
from datetime import UTC, datetime

from _support import USER_PASSWORD
from test_contracts import ContractTestCase

from contrato_tech.domain.identity import Role


class WarrantyTestCase(ContractTestCase):
    """Contrato con miembros cliente, desarrollador y revisor."""

    def setUp(self) -> None:
        super().setUp()
        self.client_user = self.create_user(Role.CLIENT)
        self.developer_user = self.create_user(Role.DEVELOPER)
        self.reviewer_user = self.create_user(Role.REVIEWER)
        self.outsider_user = self.create_user(Role.CLIENT)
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
        self.outsider_auth = self.login(self.outsider_user.email, USER_PASSWORD)

    def _warranties_path(self) -> str:
        return f"/api/v1/contracts/{self.contract_id}/warranties"

    def _create_warranty(self, *, auth=None, **overrides):
        body = {
            "contract_version_number": 1,
            "title": "Garantia fase 1",
            "start_date": "2026-03-01",
            "end_date": "2026-06-01",
            "support_conditions": (
                "Soporte de lunes a viernes de 8:00 a 18:00 sobre defectos atribuibles al desarrollo."
            ),
            "support_channels": ["Mesa de ayuda", "Correo electronico"],
            "response_sla_hours": 8,
            "resolution_sla_hours": 48,
        }
        body.update(overrides)
        return self.request(
            "POST",
            self._warranties_path(),
            auth=auth or self.admin_auth,
            body=body,
        )

    def test_ciclo_completo_garantia_defecto_correccion_y_verificacion(self) -> None:
        # 1. Registrar periodo de garantia y condiciones de soporte
        created = self._create_warranty(auth=self.developer_auth)
        self.assertEqual(created.status, 201, created.body)
        warranty = created.json()["warranty"]
        warranty_id = warranty["id"]
        self.assertEqual(warranty["status"], "active")
        self.assertFalse(warranty["expired"])
        self.assertTrue(warranty["in_warranty_period"])

        # 2. Actualizar condiciones de soporte
        updated = self.request(
            "PATCH",
            f"{self._warranties_path()}/{warranty_id}",
            auth=self.client_auth,
            body={"response_sla_hours": 4},
        )
        self.assertEqual(updated.status, 200, updated.body)
        self.assertEqual(updated.json()["warranty"]["response_sla_hours"], 4)

        # 3. Reportar defecto posterior a la entrega
        defect_res = self.request(
            "POST",
            f"{self._warranties_path()}/{warranty_id}/defects",
            auth=self.client_auth,
            body={
                "title": "Falla al exportar PDF del contrato",
                "description": "Al pulsar Exportar PDF con caracteres especiales retorna error 500.",
                "severity": "high",
            },
        )
        self.assertEqual(defect_res.status, 201, defect_res.body)
        defect = defect_res.json()["defect"]
        defect_id = defect["id"]
        self.assertEqual(defect["defect_number"], 1)
        self.assertEqual(defect["status"], "open")

        # 4. Desarrollador registra diagnostico y luego envia correccion
        diag_res = self.request(
            "POST",
            f"{self._warranties_path()}/{warranty_id}/defects/{defect_id}/corrections",
            auth=self.developer_auth,
            body={
                "action_type": "diagnosis",
                "summary": "Se identifico problema de codificacion UTF-8 en la plantilla PDF.",
            },
        )
        self.assertEqual(diag_res.status, 201, diag_res.body)
        self.assertEqual(diag_res.json()["defect"]["status"], "in_progress")

        fix_res = self.request(
            "POST",
            f"{self._warranties_path()}/{warranty_id}/defects/{defect_id}/corrections",
            auth=self.developer_auth,
            body={
                "action_type": "fix_submitted",
                "summary": "Se normalizo el encoding UTF-8 antes de renderizar el PDF.",
                "evidence_note": "Commit abc1234 y prueba de regresion aprobada.",
            },
        )
        self.assertEqual(fix_res.status, 201, fix_res.body)
        self.assertEqual(fix_res.json()["defect"]["status"], "fix_submitted")

        # 5. Cliente rechaza la primera verificacion -> vuelve a in_progress
        reject_verify = self.request(
            "POST",
            f"{self._warranties_path()}/{warranty_id}/defects/{defect_id}/verify",
            auth=self.client_auth,
            body={
                "approved": False,
                "summary": "Persiste falla con tildes en el nombre del representante.",
            },
        )
        self.assertEqual(reject_verify.status, 200, reject_verify.body)
        self.assertEqual(reject_verify.json()["defect"]["status"], "in_progress")

        # 6. Desarrollador envia nueva correccion y cliente verifica positivamente
        fix2_res = self.request(
            "POST",
            f"{self._warranties_path()}/{warranty_id}/defects/{defect_id}/corrections",
            auth=self.developer_auth,
            body={
                "action_type": "fix_submitted",
                "summary": "Se corrigio el escape de tildes en todos los campos del PDF.",
            },
        )
        self.assertEqual(fix2_res.status, 201, fix2_res.body)

        ok_verify = self.request(
            "POST",
            f"{self._warranties_path()}/{warranty_id}/defects/{defect_id}/verify",
            auth=self.client_auth,
            body={
                "approved": True,
                "summary": "Validado en ambiente de pruebas con tildes y eñes.",
            },
        )
        self.assertEqual(ok_verify.status, 200, ok_verify.body)
        self.assertEqual(ok_verify.json()["defect"]["status"], "verified")

        # 7. Historial completo de correcciones en orden
        hist = self.request(
            "GET",
            f"{self._warranties_path()}/{warranty_id}/defects/{defect_id}/corrections",
            auth=self.reviewer_auth,
        )
        self.assertEqual(hist.status, 200, hist.body)
        self.assertEqual(hist.json()["count"], 5)

    def test_validaciones_de_fechas_sla_y_periodo_vencido(self) -> None:
        bad_dates = self._create_warranty(
            start_date="2026-06-01", end_date="2026-03-01"
        )
        self.assertEqual(bad_dates.status, 422)

        bad_sla = self._create_warranty(
            response_sla_hours=48, resolution_sla_hours=24
        )
        self.assertEqual(bad_sla.status, 422)

        created = self._create_warranty(
            start_date="2026-03-01", end_date="2026-03-10"
        )
        self.assertEqual(created.status, 201)
        warranty_id = created.json()["warranty"]["id"]

        # Avanzar reloj mas alla del fin de la garantia y renovar sesion
        self.clock.set(datetime(2026, 3, 15, 10, 0, tzinfo=UTC))
        fresh_client_auth = self.login(self.client_user.email, USER_PASSWORD)
        defect_expired = self.request(
            "POST",
            f"{self._warranties_path()}/{warranty_id}/defects",
            auth=fresh_client_auth,
            body={
                "title": "Defecto fuera de periodo",
                "description": "Este defecto se reporta cuando la garantia ya vencio.",
                "severity": "medium",
            },
        )
        self.assertEqual(defect_expired.status, 409)
        self.assertEqual(defect_expired.json()["error"]["code"], "warranty_expired")

    def test_rbac_separacion_de_funciones_e_inmutabilidad(self) -> None:
        # Revisor no puede crear garantia
        denied_create = self._create_warranty(auth=self.reviewer_auth)
        self.assertEqual(denied_create.status, 403)

        # No miembro no puede leer ni operar
        denied_list = self.request(
            "GET", self._warranties_path(), auth=self.outsider_auth
        )
        self.assertEqual(denied_list.status, 403)

        warranty_id = self._create_warranty().json()["warranty"]["id"]
        defect_id = (
            self.request(
                "POST",
                f"{self._warranties_path()}/{warranty_id}/defects",
                auth=self.client_auth,
                body={
                    "title": "Error de validacion en formulario",
                    "description": "El formulario permite enviar fechas invalidas sin mensaje.",
                    "severity": "low",
                },
            )
            .json()["defect"]["id"]
        )
        self.request(
            "POST",
            f"{self._warranties_path()}/{warranty_id}/defects/{defect_id}/corrections",
            auth=self.developer_auth,
            body={
                "action_type": "fix_submitted",
                "summary": "Se agrego validacion de fecha en frontend y backend.",
            },
        )

        # Desarrollador no puede verificar su propia correccion
        self_verify = self.request(
            "POST",
            f"{self._warranties_path()}/{warranty_id}/defects/{defect_id}/verify",
            auth=self.developer_auth,
            body={"approved": True, "summary": "Auto verificacion no permitida."},
        )
        self.assertEqual(self_verify.status, 403)

        # Triggers SQLite: sin DELETE ni UPDATE en historial de correcciones
        with self.app.database.transaction() as connection:
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "DELETE FROM warranties WHERE id = ?", (warranty_id,)
                )
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "DELETE FROM warranty_defects WHERE id = ?", (defect_id,)
                )
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute(
                    "UPDATE warranty_corrections SET summary = 'alterado' WHERE defect_id = ?",
                    (defect_id,),
                )


if __name__ == "__main__":
    unittest.main()
