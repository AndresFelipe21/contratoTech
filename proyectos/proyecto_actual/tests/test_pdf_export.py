"""Pruebas de descarga de PDF del contrato."""

from __future__ import annotations

import unittest

from _support import USER_PASSWORD
from test_contracts import ContractTestCase

from contrato_tech.domain.identity import Role


class ContractPdfExportTest(ContractTestCase):
    def test_descarga_pdf_valido_y_control_de_acceso(self) -> None:
        client_user = self.create_user(Role.CLIENT)
        outsider_user = self.create_user(Role.DEVELOPER)
        admin_auth = self.login()
        created = self._create_contract(
            admin_auth,
            members=[{"user_id": client_user.id, "member_role": "client"}],
        )
        contract_id = self._contract_id(created)
        contract_code = created.json()["contract"]["code"]

        client_auth = self.login(client_user.email, USER_PASSWORD)
        pdf_res = self.request(
            "GET", f"/api/v1/contracts/{contract_id}/pdf", auth=client_auth
        )
        self.assertEqual(pdf_res.status, 200)
        self.assertEqual(pdf_res.headers.get("Content-Type"), "application/pdf")
        self.assertIn(f"{contract_code}.pdf", pdf_res.headers.get("Content-Disposition", ""))
        self.assertTrue(pdf_res.body.startswith(b"%PDF-1.4"))
        self.assertTrue(pdf_res.body.endswith(b"%%EOF\n"))
        self.assertIn(contract_code.encode("ascii"), pdf_res.body)

        outsider_auth = self.login(outsider_user.email, USER_PASSWORD)
        denied = self.request(
            "GET", f"/api/v1/contracts/{contract_id}/pdf", auth=outsider_auth
        )
        self.assertEqual(denied.status, 403)


if __name__ == "__main__":
    unittest.main()
