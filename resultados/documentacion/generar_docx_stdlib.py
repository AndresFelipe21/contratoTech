#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera un .docx valido desde el Markdown de la propuesta v0.2
usando solo la biblioteca estandar (sin python-docx ni pandoc)."""

import os
import re
import zipfile
from xml.sax.saxutils import escape

BASE = os.path.dirname(os.path.abspath(__file__))
ORIGEN = os.path.join(BASE, "Propuesta_Funcional_ContratoTech_v0.2.md")
DESTINO = os.path.join(BASE, "Propuesta_Funcional_ContratoTech_v0.2.docx")

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
INLINE = re.compile(r"(\*\*.+?\*\*|`[^`]+`)")
SEPARADOR = re.compile(r"^\|[\s:\-|]+\|$")


def esc(t):
    return escape(t)


def runs(texto):
    """Devuelve XML de runs con negrita y codigo en linea."""
    out = []
    for trozo in INLINE.split(texto):
        if not trozo:
            continue
        if trozo.startswith("**") and trozo.endswith("**") and len(trozo) > 4:
            out.append('<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % esc(trozo[2:-2]))
        elif trozo.startswith("`") and trozo.endswith("`") and len(trozo) > 2:
            out.append('<w:r><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="16"/></w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % esc(trozo[1:-1]))
        else:
            out.append('<w:r><w:t xml:space="preserve">%s</w:t></w:r>' % esc(trozo))
    return "".join(out)


def parrafo(texto, estilo=None, indent=None, italica=False, gris=False, mono=False):
    ppr = []
    if estilo:
        ppr.append('<w:pStyle w:val="%s"/>' % estilo)
    if indent is not None:
        ppr.append('<w:ind w:left="%d"/>' % indent)
    if italica or gris:
        pass
    rpr = []
    if italica:
        rpr.append("<w:i/>")
    if gris:
        rpr.append('<w:color w:val="555555"/>')
    if mono:
        rpr.append('<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="16"/>')
    if rpr:
        texto_xml = '<w:r><w:rPr>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % ("".join(rpr), esc(texto))
    else:
        texto_xml = runs(texto)
    return "<w:p><w:pPr>%s</w:pPr>%s</w:p>" % ("".join(ppr), texto_xml)


def tabla(cabecera, filas):
    n = len(cabecera)
    ancho = 9412 // max(n, 1)
    grid = "".join('<w:gridCol w:w="%d"/>' % ancho for _ in range(n))
    borde = ('<w:tblBorders>'
             '<w:top w:val="single" w:sz="4" w:color="999999"/>'
             '<w:left w:val="single" w:sz="4" w:color="999999"/>'
             '<w:bottom w:val="single" w:sz="4" w:color="999999"/>'
             '<w:right w:val="single" w:sz="4" w:color="999999"/>'
             '<w:insideH w:val="single" w:sz="4" w:color="999999"/>'
             '<w:insideV w:val="single" w:sz="4" w:color="999999"/>'
             '</w:tblBorders>')
    tblpr = '<w:tblPr><w:tblW w:w="0" w:type="auto"/>%s</w:tblPr>' % borde

    def celda(txt, header=False):
        sombra = '<w:shd w:val="clear" w:color="auto" w:fill="E7E6E6"/>' if header else ""
        contenido = esc(txt)
        if header and txt:
            contenido = '<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % esc(txt)
        elif txt:
            contenido = runs(txt)
        return ('<w:tc><w:tcPr><w:tcW w:w="%d" w:type="dxa"/>%s</w:tcPr>'
                '<w:p><w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr>%s</w:p></w:tc>'
                % (ancho, sombra, contenido))

    xml = ['<w:tbl>', tblpr, '<w:tblGrid>%s</w:tblGrid>' % grid]
    xml.append('<w:tr><w:trPr><w:tblHeader/></w:trPr>%s</w:tr>' % "".join(celda(c, True) for c in cabecera))
    for fila in filas:
        celdas = (fila + [""] * n)[:n]
        xml.append('<w:tr>%s</w:tr>' % "".join(celda(c, False) for c in celdas))
    xml.append("</w:tbl>")
    return "".join(xml)


def celdas(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def construir_documento():
    with open(ORIGEN, "r", encoding="utf-8") as f:
        lineas = f.read().splitlines()

    cuerpo = []
    en_codigo = False
    i = 0
    while i < len(lineas):
        linea = lineas[i]
        limpio = linea.strip()

        if limpio.startswith("```"):
            en_codigo = not en_codigo
            i += 1
            continue
        if en_codigo:
            cuerpo.append(parrafo(linea, mono=True))
            i += 1
            continue

        if limpio.startswith("|") and i + 1 < len(lineas) and SEPARADOR.match(lineas[i + 1].strip()):
            cabecera = celdas(limpio)
            i += 2
            filas = []
            while i < len(lineas) and lineas[i].strip().startswith("|"):
                filas.append(celdas(lineas[i]))
                i += 1
            cuerpo.append(tabla(cabecera, filas))
            cuerpo.append(parrafo(""))
            continue

        if limpio.startswith("# "):
            cuerpo.append(parrafo(limpio[2:], "Title"))
        elif limpio.startswith("## "):
            cuerpo.append(parrafo(limpio[3:], "Heading1"))
        elif limpio.startswith("### "):
            cuerpo.append(parrafo(limpio[4:], "Heading2"))
        elif limpio.startswith("#### "):
            cuerpo.append(parrafo(limpio[5:], "Heading3"))
        elif limpio.startswith(">"):
            cuerpo.append(parrafo(limpio.lstrip("> ").strip(), "IntenseQuote"))
        elif re.match(r"^[-*] ", limpio):
            cuerpo.append(parrafo("\u2022 " + limpio[2:], indent=360))
        elif re.match(r"^\d+\. ", limpio):
            cuerpo.append(parrafo(limpio, indent=360))
        elif limpio in ("---", "***"):
            pass
        elif limpio == "":
            pass
        else:
            cuerpo.append(parrafo(limpio))

        i += 1

    sect = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1247" w:right="1247" w:bottom="1247" w:left="1247" '
            'w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>')

    document = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<w:document xmlns:w="%s"><w:body>%s%s</w:body></w:document>'
                % (W_NS, "".join(cuerpo), sect))
    return document


ESTILOS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="21"/></w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="240"/></w:pPr><w:rPr><w:b/><w:sz w:val="40"/><w:color w:val="1F3864"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="360" w:after="120"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:sz w:val="30"/><w:color w:val="1F3864"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="240" w:after="80"/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:sz w:val="26"/><w:color w:val="2E5496"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="180" w:after="60"/><w:outlineLvl w:val="2"/></w:pPr><w:rPr><w:b/><w:sz w:val="23"/><w:color w:val="2E5496"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="IntenseQuote"><w:name w:val="Intense Quote"/><w:basedOn w:val="Normal"/><w:pPr><w:ind w:left="360" w:right="360"/></w:pPr><w:rPr><w:i/><w:color w:val="555555"/></w:rPr></w:style>
</w:styles>'''

CONTENT_TYPES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>'''

RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>'''

CORE = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<dc:title>ContratoTech - Propuesta funcional v0.2</dc:title>
<dc:creator>Agente Analista</dc:creator>
<dc:description>Propuesta de trabajo v0.2. NO aprobada.</dc:description>
<cp:lastModifiedBy>Orquestador</cp:lastModifiedBy>
</cp:coreProperties>'''

APP = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
<Application>ContratoTech</Application>
</Properties>'''


def main():
    document = construir_documento()
    with zipfile.ZipFile(DESTINO, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/document.xml", document)
        z.writestr("word/styles.xml", ESTILOS)
        z.writestr("docProps/core.xml", CORE)
        z.writestr("docProps/app.xml", APP)
    print("Generado:", DESTINO)


if __name__ == "__main__":
    main()
