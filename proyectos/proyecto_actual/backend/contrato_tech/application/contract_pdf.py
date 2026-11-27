"""Generador PDF 1.4 puro (sin dependencias externas) para contratos de ContratoTech.

Produce documentos A4 con membrete corporativo, ficha tecnica, tarjetas de partes,
clausulas estructuradas, resumen de entregables/pagos/garantias y bloque de firmas.
"""

from __future__ import annotations

import textwrap
from typing import Iterable, Sequence

from contrato_tech.domain.contracts import Contract, ContractVersion, Party
from contrato_tech.domain.deliverables import Deliverable
from contrato_tech.domain.warranties import Warranty

PAGE_WIDTH = 595
PAGE_HEIGHT = 842
MARGIN_X = 44
CONTENT_WIDTH = PAGE_WIDTH - (MARGIN_X * 2)  # 507 pt
TOP_Y = 796
BOTTOM_Y = 58
CONTENT_WIDTH_CHARS = 88

# Paleta corporativa (RGB 0..1)
BRAND_RGB = "0.059 0.298 0.361"      # #0F4C5C
SLATE_RGB = "0.059 0.090 0.165"      # #0F172A
MUTED_RGB = "0.350 0.420 0.490"      # #596B7D
SURFACE_RGB = "0.965 0.973 0.980"    # #F6F8FA
BORDER_RGB = "0.820 0.855 0.890"     # #D1DAE3
WHITE_RGB = "1 1 1"


def _pdf_escape(text: str) -> str:
    """Escapa texto para cadenas PDF literales en WinAnsi (cp1252)."""
    encoded = text.encode("cp1252", errors="replace")
    out: list[str] = []
    for byte in encoded:
        if byte == 0x5C:
            out.append("\\\\")
        elif byte == 0x28:
            out.append("\\(")
        elif byte == 0x29:
            out.append("\\)")
        elif 32 <= byte <= 126:
            out.append(chr(byte))
        else:
            out.append(f"\\{byte:03o}")
    return "".join(out)


class _PdfBuilder:
    def __init__(self) -> None:
        self._pages: list[list[str]] = [[]]
        self._y = TOP_Y

    def _new_page(self) -> None:
        self._pages.append([])
        self._y = TOP_Y

    def _ensure_space(self, needed: int) -> None:
        if self._y - needed < BOTTOM_Y:
            self._new_page()

    def draw_rect(
        self,
        x: float,
        y_bottom: float,
        w: float,
        h: float,
        *,
        fill_rgb: str | None = None,
        stroke_rgb: str | None = None,
        line_width: float = 0.75,
    ) -> None:
        ops: list[str] = ["q"]
        if fill_rgb:
            ops.append(f"{fill_rgb} rg")
        if stroke_rgb:
            ops.append(f"{line_width} w {stroke_rgb} RG")
        op = "B" if (fill_rgb and stroke_rgb) else ("f" if fill_rgb else "S")
        ops.append(f"{x:.2f} {y_bottom:.2f} {w:.2f} {h:.2f} re {op}")
        ops.append("Q")
        self._pages[-1].append(" ".join(ops))

    def draw_line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        *,
        stroke_rgb: str = BORDER_RGB,
        line_width: float = 0.75,
    ) -> None:
        self._pages[-1].append(
            f"q {line_width} w {stroke_rgb} RG {x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S Q"
        )

    def draw_text(
        self,
        text: str,
        *,
        x: float,
        y: float,
        font: str = "F1",
        size: float = 10,
        rgb: str = SLATE_RGB,
    ) -> None:
        escaped = _pdf_escape(text)
        self._pages[-1].append(
            f"q {rgb} rg BT /{font} {size} Tf {x:.2f} {y:.2f} Td ({escaped}) Tj ET Q"
        )

    def add_line(
        self,
        text: str,
        *,
        font: str = "F1",
        size: float = 9.5,
        leading: int = 13,
        indent: int = 0,
        rgb: str = SLATE_RGB,
    ) -> None:
        self._ensure_space(leading)
        self.draw_text(
            text, x=MARGIN_X + indent, y=self._y, font=font, size=size, rgb=rgb
        )
        self._y -= leading

    def add_wrapped(
        self,
        text: str,
        *,
        font: str = "F1",
        size: float = 9.5,
        leading: int = 13,
        indent: int = 0,
        width: int = CONTENT_WIDTH_CHARS,
        rgb: str = SLATE_RGB,
    ) -> None:
        paragraphs = (text or "").splitlines() or [""]
        for paragraph in paragraphs:
            clean = " ".join(paragraph.split())
            if not clean:
                self._y -= max(5, leading // 2)
                continue
            for line in textwrap.wrap(clean, width=width) or [""]:
                self.add_line(
                    line, font=font, size=size, leading=leading, indent=indent, rgb=rgb
                )

    def add_header_banner(
        self,
        *,
        title: str,
        code: str,
        status_label: str,
        version_label: str,
        updated_label: str,
        sha256: str | None,
    ) -> None:
        # Barra superior corporativa
        banner_h = 56
        banner_bottom = self._y - banner_h + 12
        self.draw_rect(
            MARGIN_X, banner_bottom, CONTENT_WIDTH, banner_h, fill_rgb=BRAND_RGB
        )
        self.draw_text(
            "CONTRATOTECH  ·  EXPEDIENTE CONTRACTUAL",
            x=MARGIN_X + 14,
            y=banner_bottom + banner_h - 16,
            font="F2",
            size=8,
            rgb="0.78 0.89 0.91",
        )
        title_lines = textwrap.wrap(" ".join(title.split()), width=52) or [title]
        self.draw_text(
            title_lines[0],
            x=MARGIN_X + 14,
            y=banner_bottom + 14,
            font="F2",
            size=15,
            rgb=WHITE_RGB,
        )
        self._y = banner_bottom - 10

        # Caja de ficha tecnica
        box_h = 46 if sha256 else 32
        box_bottom = self._y - box_h
        self.draw_rect(
            MARGIN_X,
            box_bottom,
            CONTENT_WIDTH,
            box_h,
            fill_rgb=SURFACE_RGB,
            stroke_rgb=BORDER_RGB,
        )
        col_w = CONTENT_WIDTH / 4.0
        meta_items = [
            ("CÓDIGO", code),
            ("ESTADO", status_label),
            ("VERSIÓN", version_label),
            ("ACTUALIZADO", updated_label),
        ]
        for idx, (label, val) in enumerate(meta_items):
            cx = MARGIN_X + 12 + idx * col_w
            self.draw_text(
                label, x=cx, y=box_bottom + box_h - 12, font="F2", size=7.5, rgb=MUTED_RGB
            )
            self.draw_text(
                val, x=cx, y=box_bottom + box_h - 24, font="F2", size=9.5, rgb=SLATE_RGB
            )
        if sha256:
            self.draw_text(
                f"Integridad SHA-256: {sha256}",
                x=MARGIN_X + 12,
                y=box_bottom + 8,
                font="F1",
                size=7.5,
                rgb=MUTED_RGB,
            )
        self._y = box_bottom - 16

    def add_section(self, title: str) -> None:
        self._y -= 6
        self._ensure_space(34)
        # Barra de acento vertical + titulo
        self.draw_rect(MARGIN_X, self._y - 2, 3, 13, fill_rgb=BRAND_RGB)
        self.draw_text(title, x=MARGIN_X + 10, y=self._y, font="F2", size=11, rgb=BRAND_RGB)
        self.draw_line(
            MARGIN_X,
            self._y - 6,
            PAGE_WIDTH - MARGIN_X,
            self._y - 6,
            stroke_rgb=BORDER_RGB,
            line_width=0.75,
        )
        self._y -= 20

    def add_parties_grid(self, parties: Sequence[Party]) -> None:
        if not parties:
            self.add_line("No hay partes registradas.", rgb=MUTED_RGB)
            return
        # Dibujar en pares de 2 columnas
        for i in range(0, len(parties), 2):
            pair = parties[i : i + 2]
            card_h = 62
            self._ensure_space(card_h + 10)
            gap = 12
            card_w = (CONTENT_WIDTH - gap) / 2.0
            card_bottom = self._y - card_h
            for col, party in enumerate(pair):
                cx = MARGIN_X + col * (card_w + gap)
                self.draw_rect(
                    cx,
                    card_bottom,
                    card_w,
                    card_h,
                    fill_rgb=SURFACE_RGB,
                    stroke_rgb=BORDER_RGB,
                )
                role = "CLIENTE" if party.party_type.value == "client" else "DESARROLLADOR"
                self.draw_text(
                    role, x=cx + 10, y=card_bottom + card_h - 13, font="F2", size=7.5, rgb=BRAND_RGB
                )
                self.draw_text(
                    (party.legal_name or "-")[:34],
                    x=cx + 10,
                    y=card_bottom + card_h - 26,
                    font="F2",
                    size=9.5,
                    rgb=SLATE_RGB,
                )
                tax = f" · ID/NIT: {party.tax_id}" if party.tax_id else ""
                self.draw_text(
                    f"Rep.: {party.representative}{tax}"[:44],
                    x=cx + 10,
                    y=card_bottom + 20,
                    font="F1",
                    size=8.5,
                    rgb=MUTED_RGB,
                )
                self.draw_text(
                    (party.email or "-")[:44],
                    x=cx + 10,
                    y=card_bottom + 8,
                    font="F1",
                    size=8.5,
                    rgb=MUTED_RGB,
                )
            self._y = card_bottom - 10

    def add_signature_block(self, parties: Sequence[Party]) -> None:
        self._y -= 6
        self._ensure_space(76)
        self.add_section("6. Aceptación y firmas de las partes")
        gap = 28
        col_w = (CONTENT_WIDTH - gap) / 2.0
        client = next((p for p in parties if p.party_type.value == "client"), None)
        dev = next((p for p in parties if p.party_type.value == "developer"), None)
        signers = [
            ("EL CLIENTE", client.legal_name if client else "____________________", client.representative if client else ""),
            ("EL DESARROLLADOR", dev.legal_name if dev else "____________________", dev.representative if dev else ""),
        ]
        line_y = self._y - 26
        for idx, (role, org, rep) in enumerate(signers):
            sx = MARGIN_X + idx * (col_w + gap)
            self.draw_line(sx, line_y, sx + col_w, line_y, stroke_rgb=SLATE_RGB, line_width=0.75)
            self.draw_text(role, x=sx, y=line_y - 12, font="F2", size=8, rgb=BRAND_RGB)
            self.draw_text(org[:38], x=sx, y=line_y - 23, font="F2", size=9, rgb=SLATE_RGB)
            if rep:
                self.draw_text(f"Rep.: {rep}"[:40], x=sx, y=line_y - 34, font="F1", size=8, rgb=MUTED_RGB)
        self._y = line_y - 44

    def add_gap(self, points: int = 8) -> None:
        self._y -= points

    def build(self, *, footer_prefix: str) -> bytes:
        total_pages = len(self._pages)
        objects: list[bytes] = [b"<< /Type /Catalog /Pages 2 0 R >>"]
        page_ids: list[int] = []
        next_obj_id = 5
        page_objects: list[tuple[int, int, bytes]] = []

        for idx, ops in enumerate(self._pages, start=1):
            footer_rule = (
                f"q 0.5 w {BORDER_RGB} RG {MARGIN_X} 42 m {PAGE_WIDTH - MARGIN_X} 42 l S Q"
            )
            left_footer = _pdf_escape(footer_prefix)
            right_footer = _pdf_escape(f"Página {idx} de {total_pages}")
            footer_ops = [
                footer_rule,
                f"q {MUTED_RGB} rg BT /F1 8 Tf {MARGIN_X} 29 Td ({left_footer}) Tj ET Q",
                f"q {MUTED_RGB} rg BT /F1 8 Tf {PAGE_WIDTH - MARGIN_X - 58} 29 Td ({right_footer}) Tj ET Q",
            ]
            stream_bytes = "\n".join(list(ops) + footer_ops).encode("latin-1")
            page_id = next_obj_id
            content_id = next_obj_id + 1
            next_obj_id += 2
            page_ids.append(page_id)
            page_objects.append((page_id, content_id, stream_bytes))

        kids_str = " ".join(f"{pid} 0 R" for pid in page_ids)
        objects.append(
            f"<< /Type /Pages /Kids [{kids_str}] /Count {len(page_ids)} >>".encode(
                "ascii"
            )
        )
        objects.append(
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"
        )
        objects.append(
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>"
        )

        for _, content_id, stream_bytes in page_objects:
            objects.append(
                f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_WIDTH} {PAGE_HEIGHT}] "
                f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> "
                f"/Contents {content_id} 0 R >>".encode("ascii")
            )
            objects.append(
                f"<< /Length {len(stream_bytes)} >>\nstream\n".encode("ascii")
                + stream_bytes
                + b"\nendstream"
            )

        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets: list[int] = [0]
        for obj_num, obj_body in enumerate(objects, start=1):
            offsets.append(len(out))
            out.extend(f"{obj_num} 0 obj\n".encode("ascii"))
            out.extend(obj_body)
            out.extend(b"\nendobj\n")

        xref_pos = len(out)
        out.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
        out.extend(b"0000000000 65535 f \n")
        for offset in offsets[1:]:
            out.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
        out.extend(
            f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref_pos}\n%%EOF\n".encode("ascii")
        )
        return bytes(out)


def _extract_clauses(content: dict) -> list[dict[str, object]]:
    clauses = content.get("clauses")
    if isinstance(clauses, list) and clauses:
        return [c for c in clauses if isinstance(c, dict)]
    sections = content.get("sections")
    if isinstance(sections, list):
        return [
            {"title": s.get("key", "Sección"), "text": s.get("text", "")}
            for s in sections
            if isinstance(s, dict)
        ]
    return []


def render_contract_pdf(
    *,
    contract: Contract,
    parties: Sequence[Party] = (),
    version: ContractVersion | None,
    deliverables: Sequence[Deliverable] = (),
    warranties: Sequence[Warranty] = (),
    payment_summary: dict[str, object] | None = None,
) -> bytes:
    """Genera el documento PDF completo del contrato."""
    pdf = _PdfBuilder()

    status_map = {"draft": "Borrador", "active": "Vigente", "closed": "Cerrado"}
    version_str = (
        f"v{contract.current_version_number}"
        if contract.current_version_number
        else (f"v{version.version_number}" if version else "—")
    )
    updated_str = contract.updated_at.strftime("%d/%m/%Y")
    version_hash = version.public_dict().get("content_sha256") if version else None

    pdf.add_header_banner(
        title=contract.title,
        code=contract.code,
        status_label=status_map.get(contract.status.value, contract.status.value),
        version_label=version_str,
        updated_label=updated_str,
        sha256=str(version_hash) if version_hash else None,
    )

    # 1. Partes
    pdf.add_section("1. Partes del contrato")
    pdf.add_parties_grid(parties)

    # 2. Alcance y clausulas
    pdf.add_section("2. Alcance y cláusulas del contrato")
    if version is None:
        pdf.add_line("El contrato aún no tiene versiones registradas.", rgb=MUTED_RGB)
    else:
        pdf.add_wrapped(
            f"Versión v{version.version_number} · {version.title}",
            font="F2",
            size=9.5,
        )
        pdf.add_wrapped(f"Resumen del alcance: {version.scope_summary}", rgb=MUTED_RGB)
        pdf.add_wrapped(f"Motivo del cambio: {version.change_reason}", rgb=MUTED_RGB)
        pdf.add_gap(6)
        clauses = _extract_clauses(version.content)
        for idx, clause in enumerate(clauses, start=1):
            title = str(clause.get("title") or f"Cláusula {idx}")
            text = str(clause.get("text") or "")
            pdf.add_wrapped(f"{idx}. {title}", font="F2", size=9.5, leading=13, rgb=SLATE_RGB)
            pdf.add_wrapped(text, indent=12, width=84, size=9.2, leading=12.5, rgb=MUTED_RGB)
            pdf.add_gap(4)

    # 3. Entregables
    pdf.add_section("3. Entregables pactados")
    if not deliverables:
        pdf.add_line("Sin entregables registrados.", rgb=MUTED_RGB)
    else:
        for idx, item in enumerate(deliverables, start=1):
            due = f" · Vence: {item.due_date.isoformat()}" if item.due_date else ""
            pdf.add_wrapped(
                f"{idx}. {item.title} ({item.status.value}{due})",
                font="F2",
                size=9.5,
            )
            pdf.add_wrapped(item.description, indent=12, width=84, size=9, rgb=MUTED_RGB)

    # 4. Pagos
    pdf.add_section("4. Obligaciones de pago")
    if not payment_summary or not payment_summary.get("plan"):
        pdf.add_line("Sin plan de pagos registrado.", rgb=MUTED_RGB)
    else:
        plan = payment_summary["plan"]
        total = float(plan.get("total_amount_cents", 0)) / 100.0
        currency = plan.get("currency", "COP")
        pdf.add_wrapped(f"Valor contractual: {currency} {total:,.2f}", font="F2")
        pdf.add_wrapped(f"Condiciones: {plan.get('payment_terms', '')}", rgb=MUTED_RGB)
        installments: Iterable[dict] = payment_summary.get("installments") or ()
        for inst in installments:
            amt = float(inst.get("amount_cents", 0)) / 100.0
            pdf.add_wrapped(
                f"· #{inst.get('installment_number')} {inst.get('title')}: {currency} {amt:,.2f} [{inst.get('status')}]",
                indent=10,
                size=9,
            )

    # 5. Garantias
    pdf.add_section("5. Garantías y condiciones de soporte")
    if not warranties:
        pdf.add_line("Sin períodos de garantía registrados.", rgb=MUTED_RGB)
    else:
        for w in warranties:
            res_sla = f" / Resolución: {w.resolution_sla_hours}h" if w.resolution_sla_hours else ""
            pdf.add_wrapped(
                f"· {w.title} ({w.start_date.isoformat()} al {w.end_date.isoformat()}) [{w.status.value}]",
                font="F2",
                size=9.5,
            )
            pdf.add_wrapped(
                f"SLA Respuesta: {w.response_sla_hours}h{res_sla} · Canales: {', '.join(w.support_channels)}",
                indent=10,
                size=9,
                rgb=MUTED_RGB,
            )
            pdf.add_wrapped(
                f"Condiciones: {w.support_conditions}",
                indent=10,
                width=84,
                size=9,
                rgb=MUTED_RGB,
            )

    # 6. Firmas
    pdf.add_signature_block(parties)

    return pdf.build(footer_prefix=f"ContratoTech · Expediente {contract.code}")
