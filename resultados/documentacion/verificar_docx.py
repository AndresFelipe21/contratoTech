#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifica integridad y contenido del .docx generado."""

import os
import re
import zipfile
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.abspath(__file__))
DOCX = os.path.join(BASE, "Propuesta_Funcional_ContratoTech_v0.2.docx")
MD = os.path.join(BASE, "Propuesta_Funcional_ContratoTech_v0.2.md")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

ok = True


def check(cond, msg):
    global ok
    print(("OK   " if cond else "FALLA") + " | " + msg)
    if not cond:
        ok = False


check(os.path.exists(DOCX), "el archivo .docx existe")
tam = os.path.getsize(DOCX)
check(tam > 20000, "tamano del .docx: %d bytes" % tam)

with zipfile.ZipFile(DOCX) as z:
    check(z.testzip() is None, "integridad del ZIP")
    nombres = set(z.namelist())
    for parte in ("[Content_Types].xml", "_rels/.rels", "word/document.xml", "word/styles.xml"):
        check(parte in nombres, "parte presente: " + parte)
    xml_doc = z.read("word/document.xml")

raiz = ET.fromstring(xml_doc)
texto = "".join(t.text or "" for t in raiz.iter(W + "t"))
tablas = len(list(raiz.iter(W + "tbl")))
parrafos = len(list(raiz.iter(W + "p")))
check(len(texto) > 40000, "texto extraido: %d caracteres" % len(texto))
check(tablas == 39, "tablas: %d (esperadas 39)" % tablas)
check(parrafos >= 800, "parrafos: %d" % parrafos)

with open(MD, "r", encoding="utf-8") as f:
    md = f.read()
texto_md = re.sub(r"[#*`>|]", "", md)
texto_md = re.sub(r"\s+", "", texto_md)
texto_docx = re.sub(r"\s+", "", texto)
ratio = len(texto_docx) / max(len(texto_md), 1)
check(ratio > 0.95, "cobertura de texto frente al .md: %.1f%%" % (ratio * 100))

grupos = {
    "DP": (1, 26), "AF": (1, 8), "RSF": (1, 23), "RF": (1, 27),
    "CU": (1, 27), "RN": (1, 12), "CV": (1, 15), "RP": (1, 23),
}
for pref, (a, b) in grupos.items():
    faltan = [("%s-%02d" % (pref, n)) for n in range(a, b + 1) if ("%s-%02d" % (pref, n)) not in texto]
    check(not faltan, "%s: %d/%d presentes%s" % (pref, b - a + 1 - len(faltan), b - a + 1,
          "" if not faltan else " (faltan %s)" % ", ".join(faltan)))

secciones = ["1. Objeto", "2. Resumen ejecutivo", "5. Decisiones", "6. Funcionalidades",
             "9. Permisos", "10. Reglas de negocio", "11. Casos de uso",
             "12. Criterios de aceptación", "13. Resolución de las tensiones",
             "16. Cobertura", "17. Tratamiento", "22. Control de aprobación"]
faltan_sec = [s for s in secciones if s not in texto]
check(not faltan_sec, "secciones clave presentes" + ("" if not faltan_sec else " (faltan: %s)" % faltan_sec))

print("RESULTADO GLOBAL:", "CONFORME" if ok else "NO CONFORME")
raise SystemExit(0 if ok else 1)
