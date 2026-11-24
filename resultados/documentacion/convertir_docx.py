#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Convierte Propuesta_Funcional_ContratoTech_v0.2.md a .docx con formato.

Estado: NO EJECUTADO. Se entrega porque el entorno del Agente Analista no dispone
de ejecución de comandos (ni python, ni pandoc, ni PowerShell), por lo que el .docx
no pudo generarse ni verificarse en esa sesión.

Requisito: python-docx  (pip install python-docx)  -- no instalar sin autorización.

Uso:
    python convertir_docx.py

Genera, junto a este script:
    Propuesta_Funcional_ContratoTech_v0.2.docx

Alternativa sin python-docx (si pandoc está disponible):
    pandoc Propuesta_Funcional_ContratoTech_v0.2.md -o Propuesta_Funcional_ContratoTech_v0.2.docx
"""

import os
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

BASE = os.path.dirname(os.path.abspath(__file__))
ORIGEN = os.path.join(BASE, "Propuesta_Funcional_ContratoTech_v0.2.md")
DESTINO = os.path.join(BASE, "Propuesta_Funcional_ContratoTech_v0.2.docx")

INLINE = re.compile(r"(\*\*.+?\*\*|`[^`]+`)")


def add_inline(paragraph, texto):
    """Añade texto con negritas y código en línea."""
    for trozo in INLINE.split(texto):
        if not trozo:
            continue
        if trozo.startswith("**") and trozo.endswith("**") and len(trozo) > 4:
            run = paragraph.add_run(trozo[2:-2])
            run.bold = True
        elif trozo.startswith("`") and trozo.endswith("`") and len(trozo) > 2:
            run = paragraph.add_run(trozo[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(9)
        else:
            paragraph.add_run(trozo)


def es_separador(linea):
    return bool(re.fullmatch(r"\|[\s:\-|]+\|", linea.strip()))


def celdas(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def main():
    if not os.path.exists(ORIGEN):
        raise SystemExit("No se encontró el archivo de origen: %s" % ORIGEN)

    with open(ORIGEN, "r", encoding="utf-8") as f:
        lineas = f.read().splitlines()

    doc = Document()

    seccion = doc.sections[0]
    seccion.page_height = Cm(29.7)
    seccion.page_width = Cm(21.0)
    seccion.top_margin = Cm(2.2)
    seccion.bottom_margin = Cm(2.2)
    seccion.left_margin = Cm(2.2)
    seccion.right_margin = Cm(2.2)

    estilo = doc.styles["Normal"]
    estilo.font.name = "Calibri"
    estilo.font.size = Pt(10.5)

    en_codigo = False
    i = 0
    while i < len(lineas):
        linea = lineas[i]
        limpio = linea.strip()

        # Bloques de código
        if limpio.startswith("```"):
            en_codigo = not en_codigo
            i += 1
            continue
        if en_codigo:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(0)
            run = p.add_run(linea)
            run.font.name = "Consolas"
            run.font.size = Pt(8)
            i += 1
            continue

        # Tablas
        if limpio.startswith("|") and i + 1 < len(lineas) and es_separador(lineas[i + 1]):
            cabecera = celdas(limpio)
            i += 2
            filas = []
            while i < len(lineas) and lineas[i].strip().startswith("|"):
                filas.append(celdas(lineas[i]))
                i += 1
            tabla = doc.add_table(rows=1, cols=len(cabecera))
            tabla.style = "Table Grid"
            for j, texto in enumerate(cabecera):
                celda = tabla.rows[0].cells[j]
                celda.text = ""
                p = celda.paragraphs[0]
                add_inline(p, texto)
                for run in p.runs:
                    run.bold = True
                    run.font.size = Pt(8)
            for fila in filas:
                celdas_fila = tabla.add_row().cells
                for j in range(len(cabecera)):
                    texto = fila[j] if j < len(fila) else ""
                    celdas_fila[j].text = ""
                    p = celdas_fila[j].paragraphs[0]
                    add_inline(p, texto)
                    for run in p.runs:
                        run.font.size = Pt(8)
            doc.add_paragraph()
            continue

        # Encabezados
        if limpio.startswith("# "):
            p = doc.add_heading(level=0)
            add_inline(p, limpio[2:])
        elif limpio.startswith("## "):
            p = doc.add_heading(level=1)
            add_inline(p, limpio[3:])
        elif limpio.startswith("### "):
            p = doc.add_heading(level=2)
            add_inline(p, limpio[4:])
        elif limpio.startswith("#### "):
            p = doc.add_heading(level=3)
            add_inline(p, limpio[5:])
        # Cita
        elif limpio.startswith(">"):
            p = doc.add_paragraph(style="Intense Quote")
            add_inline(p, limpio.lstrip("> ").strip())
        # Listas
        elif re.match(r"^[-*] ", limpio):
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, limpio[2:])
        elif re.match(r"^\d+\. ", limpio):
            p = doc.add_paragraph(style="List Number")
            add_inline(p, re.sub(r"^\d+\. ", "", limpio))
        # Separador horizontal
        elif limpio in ("---", "***"):
            pass
        elif limpio == "":
            pass
        else:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_inline(p, limpio)

        i += 1

    doc.save(DESTINO)
    print("Generado: %s" % DESTINO)


if __name__ == "__main__":
    main()
