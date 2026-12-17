#!/usr/bin/env python3
"""Presentación del informe, en PowerPoint. Tinta, cobre y papel."""

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

W, H = 13.333, 7.5
NAVY = RGBColor(0x0B, 0x25, 0x45)
COPPER = RGBColor(0xC6, 0x5D, 0x12)
PAPER = RGBColor(0xF7, 0xF4, 0xEE)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
MUTED = RGBColor(0x5E, 0x6A, 0x78)
BURG = RGBColor(0x7A, 0x2E, 0x2E)
ROSE = RGBColor(0xF6, 0xEE, 0xEC)
LINE = RGBColor(0xDD, 0xD6, 0xCB)
PALE = RGBColor(0xE6, 0xEA, 0xF0)
NAVY2 = RGBColor(0x3D, 0x51, 0x6A)
SOFT = RGBColor(0xC5, 0xCB, 0xD4)
SERIF = "Georgia"
SANS = "Calibri"
LOGO = "/Users/jackpaitan/maestria-unu/gestion-proyectos-ti/entregables/images/logo-unu.png"
OUT = "/Users/jackpaitan/maestria-unu/gestion-proyectos-ti/entregables/entregable-final/presentacion.pptx"


def _anchor(tf, anchor):
    tf._txBody.bodyPr.set("anchor", anchor)


def _run(p, text, font, size, color, bold=False, align=None):
    if align is not None:
        p.alignment = align
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", font)
    return run


def box(slide, l, t, w, h, lines, align=PP_ALIGN.LEFT, anchor="t"):
    sh = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = Emu(0)
    tf.margin_right = Emu(0)
    tf.margin_top = Emu(0)
    tf.margin_bottom = Emu(0)
    _anchor(tf, anchor)
    for i, ln in enumerate(lines):
        text, font, size, color, bold = ln
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        _run(p, text, font, size, color, bold, align)
    return sh


def T(text, size=15, color=NAVY, bold=False, font=SANS):
    return (text, font, size, color, bold)


def rect(slide, l, t, w, h, fill, line=None, lw=0.75, radius=None):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(kind, Inches(l), Inches(t), Inches(w), Inches(h))
    if radius:
        sh.adjustments[0] = radius
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(lw)
    sh.shadow.inherit = False
    return sh


def oval(slide, cx, cy, d, fill, text="", font_color=WHITE, size=11, line=None):
    sh = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(cx - d / 2), Inches(cy - d / 2), Inches(d), Inches(d)
    )
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(1.0)
    sh.shadow.inherit = False
    if text:
        tf = sh.text_frame
        tf.word_wrap = False
        tf.margin_left = Emu(0)
        tf.margin_right = Emu(0)
        tf.margin_top = Emu(0)
        tf.margin_bottom = Emu(0)
        _anchor(tf, "ctr")
        _run(tf.paragraphs[0], text, SANS, size, font_color, True, PP_ALIGN.CENTER)
    return sh


def paper(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = PAPER


def footer(slide, n, total=14):
    rect(slide, 0.72, 7.08, 11.9, 0.01, LINE)
    box(slide, 0.72, 7.14, 4.2, 0.28, [T("Banca Personas", 11, MUTED)])
    box(slide, 4.6, 7.14, 4.2, 0.28, [T("Agente financiero personal", 11, MUTED)], PP_ALIGN.CENTER)
    box(slide, 10.6, 7.14, 2.0, 0.28, [T(f"{n}  /  {total}", 11, MUTED)], PP_ALIGN.RIGHT)


def head(slide, title, subtitle=None):
    box(slide, 0.72, 0.32, 11.8, 0.48, [T(title, 28, NAVY, True, SERIF)])
    if subtitle:
        box(slide, 0.72, 0.82, 11.8, 0.32, [T(subtitle, 14, MUTED)])
    rect(slide, 0.72, 1.22, 1.15, 0.015, COPPER)


def new(prs, n=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    paper(slide)
    if n:
        footer(slide, n)
    return slide


def build():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    prs.core_properties.title = "Agente financiero personal"
    prs.core_properties.author = (
        "Franco Stywar Antony Vargas Chino; Albert Christian Hidalgo Sánchez; "
        "Sergio Perez Ruiz; Carlos E. Ruiz Perez; Dennis Jack Paitan Cano"
    )
    prs.core_properties.subject = "Universidad Nacional de Ucayali · Noviembre 2026"

    cover(prs)
    s_problema(prs)
    s_objetivo(prs)
    s_limite(prs)
    s_habilidades(prs)
    s_viabilidad(prs)
    s_acta(prs)
    s_linea(prs)
    s_enfoque(prs)
    s_control(prs)
    s_calidad(prs)
    s_cierre(prs)
    s_lecturas(prs)
    gracias(prs)
    prs.save(OUT)


def cover(prs):
    s = new(prs)
    rect(s, 0, 0, 4.7, H, NAVY)
    s.shapes.add_picture(LOGO, Inches(1.15), Inches(2.05), Inches(2.4), Inches(2.8))
    box(s, 5.25, 0.95, 7.4, 0.22, [T("Universidad Nacional de Ucayali", 15, NAVY, True, SERIF)])
    box(s, 5.25, 1.28, 7.4, 0.7, [
        T("Escuela de Posgrado", 13, MUTED),
        T("Maestría en Ingeniería de Sistemas", 13, MUTED),
        T("con mención en Gestión de Tecnologías de la Información", 13, MUTED),
    ])
    box(s, 5.25, 2.12, 7.4, 0.28, [T("Docente: Dr. Horacio Soriano Alava, PMP", 13, MUTED)])
    rect(s, 5.25, 2.58, 1.15, 0.018, COPPER)
    box(s, 5.25, 2.82, 7.5, 1.15, [
        T("Agente financiero", 34, NAVY, True, SERIF),
        T("personal.", 34, NAVY, True, SERIF),
    ])
    box(s, 5.25, 4.15, 7.4, 0.3, [T("Banca Móvil y banca por internet", 16, NAVY)])
    box(s, 5.25, 4.48, 7.4, 0.3, [T("Banca Personas", 15, COPPER, True)])
    box(s, 5.25, 5.05, 7.4, 1.45, [
        T("Franco Stywar Antony Vargas Chino", 13, NAVY),
        T("Albert Christian Hidalgo Sánchez", 13, NAVY),
        T("Sergio Perez Ruiz", 13, NAVY),
        T("Carlos E. Ruiz Perez", 13, NAVY),
        T("Dennis Jack Paitan Cano", 13, NAVY),
    ])
    box(s, 5.25, 6.65, 7.4, 0.28, [T("Noviembre 2026", 12, MUTED)])


def tesis(prs):
    s = new(prs, 2)
    head(s, "Once meses. Un límite.", "La decisión que este trabajo sostiene")
    box(s, 0.72, 1.7, 12, 0.7, [T("Informa y simula.", 36, NAVY, True, SERIF)])
    box(s, 0.72, 2.65, 12, 0.4, [T("No asesora. No coloca. No mueve dinero.", 18, BURG)])
    metrics = [
        (0.72, "11", "meses hasta el traspaso", COPPER),
        (4.7, "1 633 000", "USD autorizados", NAVY),
        (8.7, "Cero", "operaciones del agente", BURG),
    ]
    for x, num, label, color in metrics:
        box(s, x, 3.45, 3.6, 0.7, [T(num, 32, color, True, SERIF)])
        box(s, x, 4.2, 3.6, 0.35, [T(label, 13, MUTED)])
    box(s, 0.72, 5.15, 11.5, 0.6, [
        T("Los 500 000 permisos y el VAN vienen después del cierre. No son la meta del mes 11.", 14, MUTED)
    ])


def partes(prs):
    s = new(prs, 3)
    head(s, "Seis partes. Un solo hilo.", "Lo que el informe deja fijo")
    rows = [
        ("01", "Caso", "Por qué se hace y cuánto se autoriza."),
        ("02", "Línea base", "Cuarenta y cuatro semanas y la ruta crítica."),
        ("03", "Piloto", "Consulta entre las semanas 17 y 24."),
        ("04", "Flujo", "36 semanas de plan y 8 de piloto."),
        ("05", "Control", "Dos relojes si la vista se atrasa."),
        ("06", "Calidad", "Cada verificación tiene semana."),
    ]
    y = 1.55
    for num, title, det in rows:
        box(s, 0.72, y, 0.7, 0.42, [T(num, 16, COPPER, True, SERIF)], anchor="ctr")
        box(s, 1.6, y, 2.6, 0.42, [T(title, 16, NAVY, True)], anchor="ctr")
        box(s, 4.3, y, 8, 0.42, [T(det, 15, MUTED)], anchor="ctr")
        y += 0.72
    box(s, 0.72, 6.0, 11.5, 0.4, [T("El cierre es la semana 44. No abre otro presupuesto ni otra fecha.", 14, MUTED)])


def problematica(prs):
    s = new(prs, 4)
    head(s, "La problemática.", "Caso. Lo que el cliente ya tiene, y lo que no")
    rows = [
        ("01", "Ya tiene la aplicación, la banca por internet y Yape."),
        ("02", "No tiene un agente propio, a cualquier hora, sobre su posición real y solo con lo que él autorizó."),
        ("03", "Clara informa saldos y fechas. No simula ni proyecta."),
        ("04", "Salvador orienta. El banco declara que no opera, no vende y no aprueba."),
    ]
    y = 1.7
    for num, text in rows:
        box(s, 0.72, y, 0.7, 0.7, [T(num, 18, COPPER, True, SERIF)], anchor="ctr")
        box(s, 1.6, y, 10.6, 0.7, [T(text, 16, NAVY)], anchor="ctr")
        y += 0.95
    box(s, 0.72, 5.7, 11.5, 0.5, [T(
        "El 76 % describe la escala del banco. No son los usuarios de este agente.", 15, MUTED,
    )])


def problema(prs):
    s = new(prs, 5)
    head(s, "El problema.", "Caso")
    box(s, 0.72, 1.55, 11.8, 1.15, [T(
        "Los clientes digitales de Banca Personas no tienen un asistente que, con su consentimiento, les informe la posición vigente y les deje simular un crédito, un plan o una oferta antes de decidir.",
        18, NAVY,
    )])
    rows = [
        ("Conversión", "La simulación no llega a convertirse en producto."),
        ("Endeudamiento", "El cliente decide sin una proyección previa."),
        ("La vista", "Si no está vigente, el agente no responde con el histórico ni completa el vacío."),
    ]
    y = 3.05
    for k, v in rows:
        rect(s, 0.72, y + 0.14, 0.08, 0.08, COPPER)
        box(s, 1.05, y, 2.5, 0.55, [T(k, 15, COPPER, True)], anchor="ctr")
        box(s, 3.7, y, 8.5, 0.55, [T(v, 16, NAVY)], anchor="ctr")
        y += 0.85


def digital(prs):
    s = new(prs, 6)
    head(s, "El 76 % ya es digital.", "Caso")
    rect(s, 0.72, 2.15, 8.36, 0.62, NAVY)
    rect(s, 9.08, 2.15, 2.64, 0.62, PALE)
    box(s, 0.9, 2.22, 8.0, 0.48, [T("76 % ya entra por un canal digital", 16, WHITE, True)], anchor="ctr")
    box(s, 9.08, 2.22, 2.64, 0.48, [T("24 %", 14, MUTED, True)], PP_ALIGN.CENTER, "ctr")
    notes = [
        (0.72, "Nadie informa la posición."),
        (4.55, "El saldo no se mueve."),
        (8.4, "Sin cifra si la vista venció."),
    ]
    for i, (x, text) in enumerate(notes):
        rect(s, x, 3.15, 2.5 if i < 2 else 1.6, 0.012, COPPER if i == 2 else LINE)
        box(s, x, 3.28, 3.5, 0.4, [T(text, 14, NAVY)])
    box(s, 0.72, 4.3, 11.5, 0.7, [
        T("Sin el permiso del cliente no hay beneficio. El permiso se concede y se revoca.", 15, MUTED)
    ])


def objetivo(prs):
    s = new(prs, 7)
    head(s, "El objetivo.", "Caso. Objetivo general")
    box(s, 0.72, 1.48, 11.8, 1.05, [T(
        "Poner en producción, en diez meses y sin pasar de USD 1 633 000, un agente en Banca Móvil y en la web que informa y simula sobre la posición vigente, con tres perfiles que el cliente concede y revoca. El traspaso es el mes 11, con cero operaciones del agente.",
        16, NAVY,
    )])
    rows = [
        ("Específico", "Seis habilidades. Dos canales. Tres perfiles."),
        ("Medible", "Doce casos. Gasto dentro del autorizado. Cero operaciones."),
        ("Alcanzable", "Usa la posición y la sesión que el banco ya tiene."),
        ("Relevante", "El caso base da un VAN de USD 2,29 millones."),
        ("Temporal", "Tercer perfil en el mes 10. Traspaso en el mes 11."),
    ]
    y = 2.7
    for k, v in rows:
        rect(s, 0.72, y + 0.16, 0.08, 0.08, COPPER)
        box(s, 1.05, y, 2.3, 0.42, [T(k, 15, COPPER, True)], anchor="ctr")
        box(s, 3.4, y, 9, 0.42, [T(v, 15, NAVY)], anchor="ctr")
        y += 0.72


def limite(prs):
    s = new(prs, 8)
    head(s, "Informa y simula.", "Caso. El límite del agente")
    card(s, 0.72, 2.0, 3.7, 2.35, COPPER, None, [
        T("Sí", 22, WHITE, True, SERIF),
        T("Informa la posición vigente.", 14, WHITE),
        T("Simula con el simulador del producto.", 14, WHITE),
    ])
    nos = [
        (4.65, "No asesora", "Ni recomienda valores."),
        (7.5, "No coloca", "Ni acepta una oferta."),
        (10.35, "No mueve", "Umbral de ejecución en cero."),
    ]
    for x, title, body in nos:
        card(s, x, 2.15, 2.55, 2.05, ROSE, BURG, [
            T(title, 15, BURG, True),
            T(body, 13, NAVY),
        ])
    box(s, 0.72, 4.8, 11.8, 0.7, [T(
        "La persona confirma. El producto ejecuta. El agente no se llama asesor: no hay norma de asesoría automatizada.",
        15, MUTED,
    )])


def card(slide, l, t, w, h, fill, line, lines):
    sh = rect(slide, l, t, w, h, fill, line, 1.0, radius=0.08)
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.16)
    tf.margin_right = Inches(0.14)
    tf.margin_top = Inches(0.12)
    tf.margin_bottom = Inches(0.08)
    _anchor(tf, "ctr")
    for i, ln in enumerate(lines):
        text, font, size, color, bold = ln
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_before = Pt(6 if i else 0)
        _run(p, text, font, size, color, bold, PP_ALIGN.LEFT)
    return sh


def norma(prs):
    s = new(prs, 9)
    head(s, "La norma cierra el diseño.", "Caso")
    items = [
        (0.72, 1.7, "SBS 3274-2017", "Transparencia y simulador del crédito."),
        (6.95, 1.7, "SBS 01741-2026", "Vía humana. Sin casilla premarcada."),
        (0.72, 3.55, "SBS 504-2021", "Mínimo privilegio, traza y contrato."),
        (6.95, 3.55, "Ley 29733", "El permiso se concede y se revoca."),
    ]
    for x, y, code, text in items:
        rect(s, x, y, 5.65, 1.55, WHITE, LINE, 0.75, 0.06)
        box(s, x + 0.28, y + 0.28, 5.1, 0.4, [T(code, 16, COPPER, True, SERIF)])
        box(s, x + 0.28, y + 0.78, 5.1, 0.5, [T(text, 15, NAVY)])
    box(s, 0.72, 5.45, 11.5, 0.4, [T("El modelo no se entrena con la conversación.", 15, MUTED)])


def habilidades(prs):
    s = new(prs, 10)
    head(s, "Seis habilidades. Tres perfiles.", "Caso. El alcance")
    left = [
        ("Ver la posición", "no transfiere"),
        ("Explicar movimientos", "no abre disputa"),
        ("Simular un crédito", "no desembolsa"),
    ]
    right = [
        ("Proyectar un plan", "no aparta saldo"),
        ("Mostrar ofertas", "no las acepta"),
        ("Preparar un encargo", "no lo envía"),
    ]
    y = 1.6
    for (a, b), (c, d) in zip(left, right):
        box(s, 0.72, y, 3.3, 0.4, [T(a, 15, NAVY)], anchor="ctr")
        box(s, 4.0, y, 2.2, 0.4, [T(b, 14, BURG)], anchor="ctr")
        box(s, 6.6, y, 3.3, 0.4, [T(c, 15, NAVY)], anchor="ctr")
        box(s, 9.9, y, 2.5, 0.4, [T(d, 14, BURG)], anchor="ctr")
        y += 0.55
    rect(s, 0.72, 3.55, 2.7, 0.48, NAVY)
    rect(s, 3.42, 3.55, 3.9, 0.48, NAVY2)
    rect(s, 7.32, 3.55, 4.9, 0.48, COPPER)
    box(s, 0.72, 3.55, 2.7, 0.48, [T("Consulta", 13, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    box(s, 3.42, 3.55, 3.9, 0.48, [T("Planificación", 13, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    box(s, 7.32, 3.55, 4.9, 0.48, [T("Ofertas con confirmación", 13, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    box(s, 0.72, 4.3, 11.5, 0.6, [T(
        "Cada perfil incluye al anterior. Yape no es un perfil: solo se financia un descubrimiento.",
        15, MUTED,
    )])


def alternativas(prs):
    s = new(prs, 11)
    head(s, "Se construye dentro del banco.", "Caso. La alternativa")
    cards = [
        (0.72, False, "A0", "Seguir como está", "USD 0", "No cierra la brecha."),
        (3.85, False, "A1", "Licenciar", "USD 900 mil", "Sin permiso revocable."),
        (6.98, True, "A2", "Construir", "USD 1 633 mil", "10 meses. Datos en el banco. Vía humana."),
        (10.15, False, "A3", "Híbrida", "USD 1 100 mil", "Duplica la norma."),
    ]
    for x, on, code, name, money, note in cards:
        fill, fg, sub = (COPPER, WHITE, RGBColor(0xF6, 0xE4, 0xD4)) if on else (WHITE, NAVY, MUTED)
        line = None if on else LINE
        rect(s, x, 1.85 if on else 2.05, 2.9 if on else 2.75, 2.7 if on else 2.3, fill, line, 0.8, 0.07)
        box(s, x + 0.18, (2.05 if on else 2.25), 2.5, 0.35, [T(code, 13, fg, True)])
        box(s, x + 0.18, (2.4 if on else 2.55), 2.5, 0.4, [T(name, 18, fg, True, SERIF)])
        box(s, x + 0.18, (2.9 if on else 3.05), 2.5, 0.35, [T(money, 14, fg, True)])
        box(s, x + 0.18, (3.35 if on else 3.45), 2.5, 0.85, [T(note, 13, sub)])
    box(s, 0.72, 4.9, 11.5, 0.4, [T("A2 es la única que conserva los datos y la vía humana.", 15, MUTED)])


def bar_row(slide, y, label, value, length, fill, label_w=1.7):
    box(slide, 0.72, y - 0.06, label_w, 0.32, [T(label, 12, MUTED)], PP_ALIGN.RIGHT, "ctr")
    rect(slide, 2.55, y, length, 0.22, fill)
    box(slide, 2.55 + length + 0.12, y - 0.06, 3.2, 0.32, [T(value, 13, NAVY)], anchor="ctr")


def inversion(prs):
    s = new(prs, 12)
    head(s, "USD 1 633 000, y de dónde sale.", "Caso. La inversión del año 0")
    # 1633 -> 9.4 in
    scale = 9.4 / 1633
    x0 = 2.55
    w_capex = 1420 * scale
    w_cont = 142 * scale
    w_dir = 71 * scale
    rect(s, x0, 1.7, w_capex, 0.36, NAVY)
    rect(s, x0 + w_capex, 1.7, w_cont, 0.36, COPPER)
    rect(s, x0 + w_capex + w_cont, 1.7, w_dir, 0.36, NAVY2)
    box(s, 0.55, 1.68, 1.9, 0.4, [T("1 633 000", 13, NAVY, True)], PP_ALIGN.RIGHT, "ctr")
    box(s, 2.55, 2.15, 4.2, 0.3, [T("CAPEX  1 420 000", 13, NAVY)])
    box(s, 6.9, 2.15, 2.6, 0.3, [T("Contingencia  142 000", 13, COPPER)])
    box(s, 9.6, 2.15, 2.8, 0.3, [T("Dirección  71 000", 13, MUTED)])
    pkgs = [
        ("Vista", 480, NAVY),
        ("Pasarela", 360, NAVY2),
        ("Adaptadores", 280, RGBColor(0x6A, 0x7C, 0x92)),
        ("Seguridad", 140, RGBColor(0x8E, 0x9A, 0xAA)),
        ("Yape", 80, SOFT),
        ("Habilitación", 80, SOFT),
    ]
    y = 2.75
    pscale = 6.4 / 480
    for name, amount, color in pkgs:
        box(s, 0.55, y - 0.04, 1.9, 0.32, [T(f"{amount:,}".replace(",", " "), 13, NAVY, True)], PP_ALIGN.RIGHT, "ctr")
        rect(s, 2.55, y, amount * pscale, 0.26, color)
        box(s, 2.55 + amount * pscale + 0.12, y - 0.04, 3, 0.32, [T(name, 13, MUTED)], anchor="ctr")
        y += 0.48
    box(s, 0.72, 5.85, 11.8, 0.7, [T(
        "La contingencia se suma, no se compone, y no tiene semana hasta que un riesgo la active. El OPEX de cinco años, USD 2 217 741, queda fuera.",
        14, MUTED,
    )])


def flujo(prs):
    s = new(prs, 13)
    head(s, "El caso pasa. La adopción lo tumba.", "Caso. Valor a cinco años. Tasa 12 %")
    kpis = [
        (0.72, "2,29", "VAN, millones de USD", COPPER),
        (4.7, "43,0 %", "TIR", NAVY),
        (8.5, "2,59", "años para recuperar", NAVY),
    ]
    for x, num, label, color in kpis:
        box(s, x, 1.48, 3.5, 0.55, [T(num, 28, color, True, SERIF)])
        box(s, x, 2.05, 3.5, 0.28, [T(label, 12, MUTED)])
    base = 4.05
    scale = 0.52
    values = [(-1.63, NAVY2, "0"), (-0.02, SOFT, "1"), (0.59, NAVY, "2"),
              (1.83, COPPER, "3"), (1.82, NAVY, "4"), (1.81, NAVY, "5")]
    xs = [0.95, 2.85, 4.75, 6.65, 8.55, 10.45]
    rect(s, 0.85, base, 11.3, 0.012, LINE)
    for x, (v, color, year) in zip(xs, values):
        h = max(0.04, abs(v) * scale)
        if v >= 0:
            rect(s, x, base - h, 0.62, h, color)
            box(s, x - 0.3, base - h - 0.28, 1.25, 0.26, [T(f"{v:.2f}".replace(".", ","), 12, COPPER if color == COPPER else NAVY, True)], PP_ALIGN.CENTER)
        else:
            rect(s, x, base, 0.62, h, color)
            box(s, x + 0.68, base + h / 2 - 0.12, 0.9, 0.26, [T(f"{v:.2f}".replace(".", ","), 12, MUTED)])
        box(s, x - 0.2, base + 1.63 * scale + 0.08, 1.05, 0.24, [T(year, 12, MUTED)], PP_ALIGN.CENTER)
    box(s, 0.72, 5.38, 11.8, 0.3, [T(
        "Millones de USD. Año 3: margen 1,44, pérdida evitada 0,63, ofertas 0,22.", 13, MUTED,
    )])
    box(s, 0.72, 5.72, 11.8, 0.32, [T(
        "Con 250 000 permisos el VAN pasa a −384 557 y la TIR a 5,1 %.", 15, BURG, True,
    )])
    box(s, 0.72, 6.1, 11.8, 0.5, [T(
        "Sin la pérdida evitada el caso todavía pasa, con TIR del 24,0 %. El TCO a cinco años es USD 3 850 741.",
        13, MUTED,
    )])


def riesgos(prs):
    s = new(prs, 14)
    head(s, "Ocho riesgos. Dos reservan la contingencia.", "Caso. El acta")
    rows = [
        ("R01   Vista vencida", 15, COPPER, True),
        ("R07   El CIO atrasa la vista", 15, COPPER, True),
        ("R03   Conversión, año 3", 15, RGBColor(0xC9, 0xD1, 0xDC), False),
        ("R04   Adopción, año 3", 15, RGBColor(0xC9, 0xD1, 0xDC), False),
        ("R02   Simulación como crédito", 10, NAVY, False),
        ("R06   Proveedor del modelo", 9, NAVY2, False),
        ("R05   Norma o devaluación", 8, SOFT, False),
        ("R08   Empujar el alcance a Yape", 8, SOFT, False),
    ]
    y = 1.55
    max_w = 6.15
    for name, sev, color, hot in rows:
        box(s, 0.55, y, 4.15, 0.38, [T(name, 13, NAVY)], PP_ALIGN.RIGHT, "ctr")
        rect(s, 4.85, y + 0.06, max_w * sev / 15, 0.26, color)
        num_color = COPPER if hot else NAVY
        box(s, 4.85 + max_w * sev / 15 + 0.1, y, 0.7, 0.38, [T(str(sev), 13, num_color, True)], anchor="ctr")
        y += 0.52
    box(s, 0.72, 5.85, 11.8, 0.7, [T(
        "La contingencia cubre R01 y R07. R03, R04, R05 y R08 siguen en el acta y no entran al control de las 44 semanas.",
        14, MUTED,
    )])


def semanas(prs):
    s = new(prs, 15)
    head(s, "Cuarenta y cuatro semanas.", "Línea base")
    rect(s, 0.95, 2.55, 11.4, 0.018, COPPER)
    hitos = [
        (0.95, "H0", "4", "Plan"),
        (2.85, "H1", "8", "Diseño"),
        (4.75, "H2", "16", "Vista"),
        (6.65, "H3", "24", "Consulta"),
        (8.55, "H4", "32", "Plan"),
        (10.45, "H5", "40", "Producción"),
        (12.35, "H6", "44", "Traspaso"),
    ]
    for x, h, sem, name in hitos:
        oval(s, x, 2.56, 0.16, COPPER)
        box(s, x - 0.7, 1.85, 1.4, 0.4, [T(h, 16, NAVY, True, SERIF)], PP_ALIGN.CENTER)
        box(s, x - 0.75, 2.75, 1.5, 0.55, [
            T(f"sem. {sem}", 12, MUTED),
            T(name, 13, NAVY),
        ], PP_ALIGN.CENTER)
    tags = [(0.72, "Must", "vista, perfiles y casos", COPPER),
            (4.7, "Should", "Yape y habilitación", NAVY),
            (8.5, "Won't", "asesorar y rediseñar", MUTED)]
    for x, k, v, c in tags:
        box(s, x, 3.7, 1.5, 0.35, [T(k, 14, c, True)])
        box(s, x + 1.45, 3.7, 2.4, 0.35, [T(v, 14, NAVY)])
    box(s, 0.72, 4.5, 11.8, 0.6, [T(
        "El mes tiene cuatro semanas. H3 cierra con los casos de Consulta. Los doce casos cierran en H5.",
        15, MUTED,
    )])


def ruta(prs):
    s = new(prs, 16)
    head(s, "La ruta crítica no se negocia.", "Línea base. Holgura cero")
    xs = [1.15 + i * 1.22 for i in range(9)]
    codes = ["01", "02", "03", "07", "09", "10", "11", "15", "16"]
    y = 2.35
    rect(s, xs[0], y - 0.01, xs[-1] - xs[0], 0.02, COPPER)
    for x, code in zip(xs, codes):
        oval(s, x, y, 0.52, NAVY, code, WHITE, 11)
    oval(s, xs[2], 3.25, 0.52, NAVY, "04", WHITE, 11)
    rect(s, xs[2] - 0.01, y + 0.26, 0.02, 0.74, COPPER)
    for x, code in ((xs[3] + 0.35, "05"), (xs[4] + 0.15, "08"), (xs[-1], "06")):
        oval(s, x, 3.25, 0.48, PAPER, code, NAVY, 11, line=NAVY2)
    box(s, xs[3] - 0.2, 3.65, 2.4, 0.3, [T("Holgura 4", 12, MUTED)])
    box(s, xs[-1] - 1.5, 3.65, 2.2, 0.3, [T("Yape · holgura 24", 12, MUTED)], PP_ALIGN.RIGHT)
    box(s, 0.72, 4.35, 11.8, 0.7, [T(
        "En tinta, holgura cero. A12, A13 y A14 entran antes de A15. En línea, pueden demorarse.",
        14, MUTED,
    )])
    box(s, 0.72, 5.05, 11.8, 0.5, [T(
        "Estas nueve tienen holgura cero. Lo demás puede demorarse sin mover la semana 44.",
        15, NAVY,
    )])


def piloto(prs):
    s = new(prs, 17)
    head(s, "El piloto no es el proyecto.", "Piloto de Consulta. Semanas 17 a 24")
    rect(s, 0.72, 1.6, 9.1, 0.48, NAVY)
    rect(s, 9.82, 1.6, 2.1, 0.48, COPPER)
    box(s, 0.72, 1.6, 9.1, 0.48, [T("36 semanas  ·  plan", 14, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    box(s, 9.82, 1.6, 2.1, 0.48, [T("8", 16, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    box(s, 0.72, 2.2, 11.5, 0.35, [T(
        "El sprint y el tablero viven en esas 8 semanas. El reparto es de semanas, no del presupuesto.",
        14, MUTED,
    )])
    people = [
        ("Franco", "Producto"),
        ("Albert", "Sprint"),
        ("Sergio", "HU-01 y HU-03"),
        ("Carlos", "HU-02 y HU-04"),
        ("Dennis", "HU-05"),
    ]
    for i, (name, role) in enumerate(people):
        x = 0.72 + i * 2.4
        box(s, x, 2.85, 2.2, 0.35, [T(name, 16, NAVY, True, SERIF)])
        box(s, x, 3.22, 2.2, 0.3, [T(role, 13, MUTED)])
    rect(s, 0.72, 3.7, 11.2, 0.012, LINE)
    box(s, 0.72, 3.95, 1.4, 0.35, [T("17–20", 16, COPPER, True)])
    box(s, 2.15, 4.0, 3.2, 0.32, [T("un cliente de prueba", 14, NAVY)], anchor="ctr")
    box(s, 6.3, 3.95, 1.0, 0.35, [T("24", 16, NAVY, True)])
    box(s, 7.3, 4.0, 3, 0.32, [T("5 000 clientes", 14, NAVY)], anchor="ctr")
    box(s, 0.72, 4.7, 11.8, 0.8, [T(
        "HU-06 a HU-10 siguen sin asignar. Franco y Albert no toman una historia del backlog. Si la semana 16 no cerró, HU-03, HU-04 y HU-05 no entran.",
        14, MUTED,
    )])


def col(slide, x, y, title, body, accent=False, faded=False):
    line = COPPER if accent else LINE
    rect(slide, x, y, 1.4, 1.55, WHITE, line, 1.15 if accent else 0.75, 0.08)
    color = MUTED if faded else NAVY
    box(slide, x + 0.06, y + 0.12, 1.28, 0.4, [T(title, 11, NAVY, True)], PP_ALIGN.CENTER)
    box(slide, x + 0.06, y + 0.55, 1.28, 0.85, [T(body, 12, color)], PP_ALIGN.CENTER)


def tableros(prs):
    s = new(prs, 18)
    head(s, "El lunes 17 hay dos tableros.", "Piloto y flujo")
    box(s, 0.72, 1.55, 3, 0.32, [T("Compromiso", 14, NAVY, True)])
    cols = [("Backlog", "HU-06\na HU-10", False), ("Por hacer", "HU-01\na HU-05", False),
            ("En curso", "vacío", True), ("Hecho", "vacío", True)]
    for i, (title, body, faded) in enumerate(cols):
        col(s, 0.72 + i * 1.52, 2.0, title, body, faded=faded)
    box(s, 7.05, 1.55, 2, 0.32, [T("Pull", 14, COPPER, True)])
    pull = [("Listo", "HU-02", False, False), ("En curso", "HU-01\nHU-03", False, True),
            ("Verifica", "vacío", True, False), ("Hecho", "vacío", True, False)]
    for i, (title, body, faded, accent) in enumerate(pull):
        col(s, 7.05 + i * 1.52, 2.0, title, body, accent=accent, faded=faded)
    box(s, 0.72, 3.85, 11.8, 0.7, [T(
        "En el pull, HU-01 y HU-03 están en curso y las dos son de Sergio. Un pull real da el segundo lugar a Carlos, con HU-02.",
        14, MUTED,
    )])
    box(s, 0.72, 4.55, 11.8, 0.5, [T(
        "El tope de dos es de la columna. Planificación y Ofertas no entran a ese tablero.",
        15, NAVY,
    )])


def plazos(prs):
    s = new(prs, 19)
    head(s, "Diez días. Solo un ejemplo.", "Flujo")
    rect(s, 0.9, 2.35, 2.05, 0.7, PALE)
    rect(s, 2.95, 2.35, 8.2, 0.7, COPPER)
    box(s, 0.9, 2.35, 2.05, 0.7, [T("2", 20, NAVY, True, SERIF)], PP_ALIGN.CENTER, "ctr")
    box(s, 2.95, 2.35, 8.2, 0.7, [T("8 días de trabajo", 16, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    for x, label, align in ((0.9, "Lunes 17", PP_ALIGN.LEFT), (2.95, "Miércoles", PP_ALIGN.LEFT), (9.6, "Viernes 18", PP_ALIGN.RIGHT)):
        box(s, x, 3.15, 1.8, 0.3, [T(label, 12, MUTED)], align)
    box(s, 0.72, 3.7, 11, 0.4, [T("Espera 2      ciclo 8      lead time 10.", 18, NAVY, True, SERIF)])
    box(s, 0.72, 4.4, 11.8, 0.9, [T(
        "No hay histórico del banco. Si la espera media pasa de 3 días hábiles, o la verificación de 2, se informa a la dirección. Antes de la primera historia en Hecho, esa cifra no existe.",
        15, MUTED,
    )])


def valor(prs):
    s = new(prs, 20)
    head(s, "No se pagó lo que no se entregó.", "Control. Viernes de la semana 16")
    rows = [
        (1.7, 10.05, NAVY, "PV    875 808", WHITE),
        (2.35, 7.29, COPPER, "EV    635 808", WHITE),
        (3.0, 7.29, RGBColor(0xE0, 0xB0, 0x86), "AC    635 808", NAVY),
    ]
    for y, w, color, label, fg in rows:
        rect(s, 0.72, y, w, 0.48, color)
        box(s, 0.88, y, w - 0.3, 0.48, [T(label, 14, fg, True)], anchor="ctr")
    kpis = [("1,00", "CPI", COPPER), ("0,726", "SPI", NAVY), ("1 491 000", "EAC", NAVY), ("48", "semana leída", BURG)]
    x = 0.72
    for num, label, color in kpis:
        box(s, x, 3.8, 2.5, 0.5, [T(num, 26, color, True, SERIF)])
        box(s, x, 4.35, 2.5, 0.3, [T(label, 12, MUTED)])
        x += 3.0
    box(s, 0.72, 5.15, 11.8, 0.8, [T(
        "Los 142 000 no tienen semana, así que no entran al valor planificado. No se pagó la mitad no entregada, USD 240 000. La semana 48 no es la línea base.",
        15, MUTED,
    )])


def relojes(prs):
    s = new(prs, 21)
    head(s, "El mismo viernes. Dos relojes.", "Control. Semana 16")
    rect(s, 0.72, 1.6, 5.7, 1.7, WHITE, LINE, 0.8, 0.06)
    rect(s, 6.7, 1.6, 5.9, 1.7, WHITE, COPPER, 1.15, 0.06)
    box(s, 0.95, 1.75, 5.2, 0.35, [T("Reloj del acta", 15, NAVY, True, SERIF)])
    box(s, 0.95, 2.15, 5.2, 0.9, [T(
        "Dos semanas de atraso. Ese viernes recién empiezan. Las historias que leen la posición salen hoy.",
        14, NAVY,
    )])
    box(s, 6.95, 1.75, 5.4, 0.35, [T("Reloj de este control", 15, COPPER, True, SERIF)])
    box(s, 6.95, 2.15, 5.4, 0.9, [T(
        "SPI 0,726 y severidad 15. Se escala hoy, no a las dos semanas.",
        14, NAVY,
    )])
    pairs = [("H2", "16", "20"), ("H3", "24", "28"), ("H4", "32", "36"), ("H5", "40", "44"), ("H6", "44", "48")]
    for i, (h, plan, lee) in enumerate(pairs):
        x = 0.9 + i * 2.4
        box(s, x, 3.6, 1.6, 0.3, [T(h, 13, MUTED, True)], PP_ALIGN.CENTER)
        box(s, x, 3.95, 1.6, 0.4, [T(plan, 22, NAVY, True, SERIF)], PP_ALIGN.CENTER)
        box(s, x, 4.4, 1.6, 0.4, [T(lee, 22, COPPER, True, SERIF)], PP_ALIGN.CENTER)
    box(s, 0.72, 5.15, 11.8, 0.9, [T(
        "Arriba, el plan. Abajo, la lectura: cuatro semanas más tarde. Lo ya acreditado no se mueve. La variación de cronograma es −240 000. Lo que falta rinde como estaba previsto.",
        14, MUTED,
    )])


def verificacion(prs):
    s = new(prs, 22)
    head(s, "Cada verificación tiene semana.", "Calidad")
    rect(s, 1.0, 2.45, 11.0, 0.015, LINE)
    points = [
        (1.3, "20", "Sesión ya abierta", "Canales", False),
        (3.7, "23", "Servicio en línea", "Proveedor", False),
        (6.15, "24 · H3", "Cierre de Consulta", "CISO, Conducta y Canales", True),
        (8.7, "32 · H4", "Texto de la simulación", "Conducta", False),
        (11.2, "40 · H5", "Doce casos y dos canales", "CISO y Canales", True),
    ]
    for x, week, what, who, strong in points:
        oval(s, x, 2.46, 0.16, NAVY if strong else COPPER)
        box(s, x - 1.15, 1.7, 2.3, 0.4, [T(week, 14, NAVY, True)], PP_ALIGN.CENTER)
        box(s, x - 1.2, 2.7, 2.4, 0.7, [
            T(what, 13, NAVY),
            T(who, 12, COPPER),
        ], PP_ALIGN.CENTER)
    box(s, 0.72, 4.0, 11.8, 0.7, [T(
        "Los 5 000 clientes no son un punto de esta línea. Nada de lo que sale en H3 se adelanta a la semana 20.",
        15, MUTED,
    )])


def compuerta(prs):
    s = new(prs, 23)
    head(s, "Un caso fallido bloquea la salida.", "Calidad")
    steps = [(0.9, "Pasarela"), (3.5, "Modelo"), (6.1, "Casos"), (8.7, "CISO")]
    for i, (x, name) in enumerate(steps):
        box(s, x, 1.85, 2.0, 0.45, [T(name, 16, NAVY, True, SERIF)])
        if i < 3:
            rect(s, x + 1.85, 2.05, 0.7, 0.015, COPPER)
    box(s, 10.7, 1.7, 2.0, 0.35, [T("Firma", 16, COPPER, True, SERIF)], PP_ALIGN.RIGHT)
    box(s, 10.5, 2.1, 2.2, 0.3, [T("o sin salida", 13, BURG)], PP_ALIGN.RIGHT)
    nums = [
        (0.72, "99,5 %", "propuesta", COPPER),
        (3.7, "Cero", "entrenamiento", NAVY),
        (6.7, "Cero", "casos fallidos", NAVY),
        (9.8, "1 hora", "propuesta", COPPER),
    ]
    for x, num, label, color in nums:
        box(s, x, 2.9, 2.6, 0.5, [T(num, 26, color, True, SERIF)])
        box(s, x, 3.45, 2.6, 0.3, [T(label, 13, MUTED)])
    box(s, 0.72, 4.3, 11.8, 1.1, [T(
        "Se paga con los USD 360 000 de la pasarela. Bajo el 99,5 %, el proveedor explica la causa en cinco días. Una exportación suspende el servicio. Un caso fallido bloquea la salida aunque el mes cumpla.",
        15, MUTED,
    )])


def firmas(prs):
    s = new(prs, 24)
    head(s, "Tres firmas. Tres semanas distintas.", "Cierre")
    rect(s, 1.5, 2.35, 9.6, 0.015, LINE)
    points = [
        (1.8, "24 · H3", NAVY, "Conducta, el texto.\nCISO, casos y traza.\nRiesgo revisa, no firma."),
        (6.4, "32 · H4", NAVY, "Conducta firma cuota,\nplazo, TCEA y total."),
        (11.0, "40 · H5", COPPER, "Las tres firmas.\nDoce casos.\nVía humana."),
    ]
    for x, title, color, body in points:
        oval(s, x, 2.36, 0.16, color)
        box(s, x - 1.6, 1.65, 3.2, 0.4, [T(title, 16, color, True, SERIF)], PP_ALIGN.CENTER)
        lines = [T(line, 14, NAVY) for line in body.split("\n")]
        box(s, x - 1.7, 2.6, 3.4, 1.3, lines, PP_ALIGN.CENTER)
    box(s, 0.72, 4.4, 11.8, 0.7, [T(
        "El director puede frenar una salida y usar la contingencia. No promete el 2 % ni compromete a Yape.",
        15, MUTED,
    )])


def traspaso(prs):
    s = new(prs, 25)
    head(s, "La semana 44 no abre otro presupuesto.", "Cierre. El traspaso")
    items = [
        (0.72, 1.6, "Banca Personas Digital", "El beneficio. No un presupuesto nuevo."),
        (6.95, 1.6, "Conducta de mercado", "Cero operaciones del agente."),
        (0.72, 3.05, "CIO", "La vista de solo lectura."),
        (6.95, 3.05, "Riesgo de Crédito", "La pérdida evitada, después del cierre."),
        (0.72, 4.5, "CISO", "La traza y el corte de la herramienta."),
        (6.95, 4.5, "Canales", "La vía humana y el límite."),
    ]
    for x, y, title, body in items:
        rect(s, x, y, 0.08, 0.7, COPPER)
        box(s, x + 0.28, y, 5.4, 0.35, [T(title, 16, NAVY, True, SERIF)])
        box(s, x + 0.28, y + 0.38, 5.4, 0.4, [T(body, 14, MUTED)])
    box(s, 0.72, 5.6, 11.8, 0.7, [T(
        "El soporte sale del OPEX. Yape queda en una decisión. La contingencia no usada sigue sin asignar. El equipo se libera.",
        14, MUTED,
    )])


def lecturas(prs):
    s = new(prs, 26)
    head(s, "Tres lecturas que este informe cierra.", "Cierre")
    items = [
        ("01", "La semana 24 pide los casos de Consulta y 5 000 clientes. Los doce casos cierran en la semana 40."),
        ("02", "El compromiso del sprint y el pull del lunes 17 no son el mismo tablero. El tope de dos no es de una persona."),
        ("03", "Conducta firma Consulta en la semana 24 y el texto de la simulación en la 32. Las tres firmas cierran en la 40."),
    ]
    y = 1.7
    for num, text in items:
        box(s, 0.72, y, 0.9, 0.7, [T(num, 22, COPPER, True, SERIF)], anchor="ctr")
        box(s, 1.8, y, 10.5, 0.8, [T(text, 16, NAVY)], anchor="ctr")
        y += 1.15
    box(s, 0.72, 5.4, 11.8, 0.6, [T(
        "Las cifras y las semanas no se tocan. La semana 48 es la lectura del escenario, no la línea base.",
        15, MUTED,
    )])


def gracias(prs):
    s = new(prs)
    s.shapes.add_picture(LOGO, Inches(5.85), Inches(0.7), Inches(1.55), Inches(1.81))
    rect(s, 6.05, 2.75, 1.15, 0.018, COPPER)
    box(s, 0.8, 3.05, 11.7, 0.8, [T("¡Gracias!", 44, NAVY, True, SERIF)], PP_ALIGN.CENTER)
    box(s, 0.8, 4.0, 11.7, 0.35, [T(
        "Universidad Nacional de Ucayali  ·  Escuela de Posgrado", 15, MUTED,
    )], PP_ALIGN.CENTER)
    box(s, 0.8, 4.4, 11.7, 0.35, [T("Docente: Dr. Horacio Soriano Alava, PMP", 15, MUTED)], PP_ALIGN.CENTER)
    box(s, 1.5, 5.15, 10.3, 0.9, [
        T("Franco Stywar Antony Vargas Chino   ·   Albert Christian Hidalgo Sánchez", 14, NAVY),
        T("Sergio Perez Ruiz   ·   Carlos E. Ruiz Perez   ·   Dennis Jack Paitan Cano", 14, NAVY),
    ], PP_ALIGN.CENTER)


def s_problema(prs):
    s = new(prs, 2)
    head(s, "Problema.", "Lo que ya existe, y lo que falta")
    rect(s, 0.72, 1.55, 5.7, 4.15, NAVY, radius=0.04)
    rect(s, 6.62, 1.55, 5.7, 4.15, COPPER, radius=0.04)
    box(s, 0.98, 1.75, 5.2, 0.4, [T("Ya tiene", 18, WHITE, True, SERIF)])
    box(s, 6.88, 1.75, 5.2, 0.4, [T("Falta", 18, WHITE, True, SERIF)])
    left = ["Aplicación", "Banca por internet", "Yape", "Clara informa", "Salvador orienta"]
    right = ["La posición vigente.", "Simular un crédito, un plan o una oferta antes de decidir.", "El permiso que el cliente concede y revoca."]
    y = 2.4
    for item in left:
        box(s, 0.98, y, 5.1, 0.42, [T(item, 16, WHITE)])
        y += 0.55
    y = 2.55
    for item in right:
        box(s, 6.88, y, 5.1, 0.85, [T(item, 16, WHITE)])
        y += 0.95
    box(s, 0.72, 5.9, 11.8, 0.45, [T(
        "El 76 % es la escala del banco. Si la vista no está vigente, no hay cifra.", 14, MUTED,
    )])


def s_objetivo(prs):
    s = new(prs, 3)
    head(s, "Objetivo.", "Mes 10 en producción. Mes 11, el traspaso. Cero operaciones")
    cards = [
        ("Específico", "6 habilidades", "2 canales"),
        ("Medible", "12 casos", "0 operaciones"),
        ("Alcanzable", "Posición y sesión", "que ya tiene el banco"),
        ("Relevante", "76 % digital", "VAN 2,29"),
        ("Temporal", "Mes 10", "Mes 11"),
    ]
    for i, (k, a, b) in enumerate(cards):
        x = 0.72 + i * 2.45
        rect(s, x, 1.85, 2.28, 3.7, WHITE, LINE, 0.75, 0.06)
        rect(s, x, 1.85, 2.28, 0.06, COPPER)
        box(s, x + 0.1, 2.1, 2.08, 0.4, [T(k, 13, COPPER, True)], PP_ALIGN.CENTER)
        box(s, x + 0.1, 2.9, 2.08, 0.9, [T(a, 16, NAVY, True)], PP_ALIGN.CENTER)
        box(s, x + 0.12, 4.0, 2.04, 0.8, [T(b, 13, MUTED)], PP_ALIGN.CENTER)


def s_limite(prs):
    s = new(prs, 4)
    head(s, "Informa y simula.", "El límite del agente")
    rect(s, 0.72, 2.0, 11.6, 1.15, NAVY, radius=0.04)
    box(s, 0.72, 2.0, 11.6, 1.15, [T("Sí. Informa la posición. Simula con el producto.", 20, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    nos = [("No asesora", "ni recomienda"), ("No coloca", "ni acepta"), ("No mueve", "umbral en cero")]
    for i, (k, v) in enumerate(nos):
        x = 0.72 + i * 3.95
        rect(s, x, 3.5, 3.7, 1.7, WHITE, BURG, 1.0, 0.06)
        box(s, x, 3.8, 3.7, 0.45, [T(k, 18, BURG, True)], PP_ALIGN.CENTER)
        box(s, x, 4.35, 3.7, 0.4, [T(v, 14, MUTED)], PP_ALIGN.CENTER)
    box(s, 0.72, 5.5, 11.6, 0.4, [T("La persona confirma. El producto ejecuta.", 15, MUTED)])


def s_habilidades(prs):
    s = new(prs, 5)
    head(s, "Seis habilidades. Tres perfiles.", "Cada una trae lo que no hace")
    skills = [
        ("Ver la posición", "no transfiere"),
        ("Explicar movimientos", "no abre disputa"),
        ("Simular un crédito", "no desembolsa"),
        ("Proyectar un plan", "no aparta saldo"),
        ("Mostrar ofertas", "no las acepta"),
        ("Preparar un encargo", "no lo envía"),
    ]
    for i, (a, b) in enumerate(skills):
        x = 0.72 + (i % 3) * 4.05
        y = 1.55 + (i // 3) * 1.45
        rect(s, x, y, 3.85, 1.25, WHITE, LINE, 0.75, 0.06)
        box(s, x, y + 0.22, 3.85, 0.4, [T(a, 15, NAVY, True)], PP_ALIGN.CENTER)
        box(s, x, y + 0.65, 3.85, 0.35, [T(b, 14, BURG)], PP_ALIGN.CENTER)
    rect(s, 0.72, 4.6, 2.9, 0.5, NAVY)
    rect(s, 3.62, 4.6, 4.2, 0.5, NAVY2)
    rect(s, 7.82, 4.6, 4.5, 0.5, COPPER)
    box(s, 0.72, 4.6, 2.9, 0.5, [T("Consulta", 14, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    box(s, 3.62, 4.6, 4.2, 0.5, [T("Planificación", 14, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    box(s, 7.82, 4.6, 4.5, 0.5, [T("Ofertas", 14, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    box(s, 0.72, 5.3, 11.6, 0.4, [T("Cada perfil incluye al anterior. Yape no es un perfil.", 14, MUTED)])


def _line(slide, points, color, width=1.75, dashed=False):
    x0, y0 = points[0]
    pen = slide.shapes.build_freeform(Inches(x0), Inches(y0))
    pen.add_line_segments([(Inches(x), Inches(y)) for x, y in points[1:]], close=False)
    shape = pen.convert_to_shape()
    shape.fill.background()
    shape.line.color.rgb = color
    shape.line.width = Pt(width)
    if dashed:
        shape.line.dash_style = MSO_LINE.DASH
    shape.shadow.inherit = False
    return shape


def s_viabilidad(prs):
    s = new(prs, 6)
    head(s, "La inversión se justifica.", "Flujo neto, en millones de USD. Tasa 12 %")
    kpis = [("2,29", "VAN", COPPER), ("43,0 %", "TIR", NAVY), ("2,59", "años para recuperar", NAVY)]
    for i, (num, label, color) in enumerate(kpis):
        x = 0.72 + i * 4.0
        box(s, x, 1.42, 3.6, 0.48, [T(num, 28, color, True, SERIF)])
        box(s, x, 1.92, 3.6, 0.26, [T(label, 13, MUTED)])
    base = 4.15
    scale = 0.72
    values = [(-1.63, NAVY2, "0"), (-0.02, SOFT, "1"), (0.59, NAVY, "2"),
              (1.83, COPPER, "3"), (1.82, NAVY, "4"), (1.81, NAVY, "5")]
    xs = [1.05, 2.95, 4.85, 6.75, 8.65, 10.55]
    rect(s, 0.85, base, 11.2, 0.012, LINE)
    for x, (v, color, year) in zip(xs, values):
        h = max(0.03, abs(v) * scale)
        label = f"{v:.2f}".replace(".", ",")
        if v >= 0:
            rect(s, x, base - h, 0.7, h, color)
            box(s, x - 0.25, base - h - 0.28, 1.2, 0.26, [T(label, 12, COPPER if color == COPPER else NAVY, True)], PP_ALIGN.CENTER)
        else:
            rect(s, x, base, 0.7, h, color)
            box(s, x + 0.74, base + 0.15, 0.85, 0.26, [T(label, 12, MUTED, True)])
        box(s, x - 0.15, base + 1.63 * scale + 0.06, 1.0, 0.24, [T(year, 12, MUTED)], PP_ALIGN.CENTER)
    box(s, 0.72, 5.7, 11.8, 0.7, [T(
        "A2 es construir: USD 1 633 000 y datos en el banco. Con 250 000 permisos el VAN pasa a −384 557. Sin la pérdida evitada la TIR sigue en 24,0 %.",
        14, MUTED,
    )])


def s_acta(prs):
    s = new(prs, 7)
    head(s, "Acta e interesados.", "Un patrocinador. Un director con límite")
    rect(s, 0.72, 1.5, 7.15, 1.05, NAVY, radius=0.04)
    rect(s, 8.05, 1.5, 4.25, 1.05, COPPER, radius=0.04)
    box(s, 0.95, 1.58, 6.7, 0.35, [T("Patrocinador", 14, WHITE, True)])
    box(s, 0.95, 1.95, 6.7, 0.4, [T("Banca Personas Digital", 16, WHITE)])
    box(s, 8.25, 1.58, 3.9, 0.35, [T("Director", 14, WHITE, True)])
    box(s, 8.25, 1.95, 3.9, 0.4, [T("Frena la salida", 16, WHITE)])
    people = [("CIO", "Vista en la semana 16"), ("Conducta", "Cero operaciones"), ("CISO", "Traza y casos"), ("Riesgo", "No firma lo que no sale")]
    for i, (k, v) in enumerate(people):
        x = 0.72 + i * 3.0
        rect(s, x, 2.8, 2.8, 1.25, WHITE, LINE, 0.75, 0.06)
        box(s, x, 2.95, 2.8, 0.35, [T(k, 14, COPPER, True)], PP_ALIGN.CENTER)
        box(s, x + 0.1, 3.35, 2.6, 0.5, [T(v, 13, NAVY)], PP_ALIGN.CENTER)
    for i, name in enumerate(("R01", "R07")):
        y = 4.3 + i * 0.48
        box(s, 0.72, y, 0.7, 0.36, [T(name, 14, NAVY, True)], PP_ALIGN.RIGHT, "ctr")
        rect(s, 1.6, y + 0.06, 8.6, 0.26, COPPER)
        box(s, 10.35, y, 0.7, 0.36, [T("15", 14, COPPER, True)], anchor="ctr")
    box(s, 0.72, 5.4, 11.6, 0.45, [T("Esas dos reservan los USD 142 000. R03 y R04 son del año 3.", 14, MUTED)])


def s_linea(prs):
    s = new(prs, 8)
    head(s, "Alcance, plazo y costo.", "Cuarenta y cuatro semanas. Holgura cero en la ruta")
    hitos = [("H0", "4"), ("H2", "16"), ("H3", "24"), ("H4", "32"), ("H5", "40"), ("H6", "44")]
    rect(s, 0.9, 1.85, 11.2, 0.015, COPPER)
    for i, (h, sem) in enumerate(hitos):
        x = 0.9 + i * 2.24
        oval(s, x, 1.86, 0.13, COPPER)
        box(s, x - 0.45, 1.42, 0.9, 0.28, [T(h, 13, NAVY, True)], PP_ALIGN.CENTER)
        box(s, x - 0.45, 1.98, 0.9, 0.26, [T(sem, 12, MUTED)], PP_ALIGN.CENTER)
    codes = ["01", "02", "03", "07", "09", "10", "11", "15", "16"]
    y = 3.05
    xs = [1.15 + i * 1.22 for i in range(9)]
    rect(s, xs[0], y - 0.012, xs[-1] - xs[0], 0.02, NAVY)
    for x, code in zip(xs, codes):
        oval(s, x, y, 0.42, NAVY, code, WHITE, 10)
    oval(s, xs[2], 3.72, 0.42, NAVY, "04", WHITE, 10)
    rect(s, xs[2] - 0.01, y + 0.21, 0.02, 0.3, NAVY)
    box(s, xs[3] - 0.1, 3.55, 6.5, 0.32, [T("A05 y A08, holgura 4      Yape, holgura 24", 13, MUTED)], anchor="ctr")
    capex, cont, direc = 1420 / 1633 * 10.6, 142 / 1633 * 10.6, 71 / 1633 * 10.6
    x0, yb = 0.9, 4.55
    rect(s, x0, yb, capex, 0.42, NAVY)
    rect(s, x0 + capex, yb, cont, 0.42, COPPER)
    rect(s, x0 + capex + cont, yb, direc, 0.42, NAVY2)
    box(s, x0 + 0.15, yb, 3, 0.42, [T("CAPEX  1 420", 13, WHITE, True)], anchor="ctr")
    box(s, 0.9, 5.15, 11.2, 0.55, [T(
        "Autorizado 1 633 000. En cobre, la contingencia, sin semana. El trabajo con semana es 1 491 000.",
        14, MUTED,
    )])


def s_enfoque(prs):
    s = new(prs, 9)
    head(s, "Enfoque de gestión.", "Predictivo en el esqueleto. El tablero vive en las 8 semanas")
    rect(s, 0.72, 1.5, 9.3, 0.46, NAVY)
    rect(s, 10.02, 1.5, 2.3, 0.46, COPPER)
    box(s, 0.72, 1.5, 9.3, 0.46, [T("36 semanas de plan", 15, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    box(s, 10.02, 1.5, 2.3, 0.46, [T("8", 16, WHITE, True)], PP_ALIGN.CENTER, "ctr")
    cols = [
        ("Listo", "sin tope", ["HU-02"], False),
        ("En curso", "máximo 2", ["HU-01", "HU-03"], True),
        ("Verificación", "máximo 1", [], False),
        ("Hecho", "sin tope", [], False),
    ]
    for i, (title, limit, cards, hot) in enumerate(cols):
        x = 0.72 + i * 3.0
        rect(s, x, 2.15, 2.8, 2.15, WHITE, LINE, 0.75, 0.05)
        box(s, x, 2.22, 2.8, 0.32, [T(title, 13, NAVY, True)], PP_ALIGN.CENTER)
        box(s, x, 2.5, 2.8, 0.26, [T(limit, 11, MUTED)], PP_ALIGN.CENTER)
        if cards:
            for j, name in enumerate(cards):
                rect(s, x + 0.25, 2.9 + j * 0.55, 2.3, 0.42, COPPER if hot else PALE, radius=0.08)
                box(s, x + 0.25, 2.9 + j * 0.55, 2.3, 0.42, [T(name, 13, WHITE if hot else NAVY, True)], PP_ALIGN.CENTER, "ctr")
        else:
            box(s, x, 3.15, 2.8, 0.4, [T("vacío", 13, SOFT)], PP_ALIGN.CENTER)
    people = [("Franco", "Producto"), ("Albert", "Sprint"), ("Sergio", "HU-01 y 03"), ("Carlos", "HU-02 y 04"), ("Dennis", "HU-05")]
    for i, (name, role) in enumerate(people):
        x = 0.72 + i * 2.4
        box(s, x, 4.5, 2.2, 0.3, [T(name, 14, NAVY, True)], PP_ALIGN.CENTER)
        box(s, x, 4.8, 2.2, 0.25, [T(role, 12, MUTED)], PP_ALIGN.CENTER)
    box(s, 0.72, 5.3, 11.6, 0.5, [T(
        "Lunes 17, si la vista cerró. Un cliente de prueba en la semana 20. Los 5 000 siguen en la 24.",
        14, MUTED,
    )])


def s_control(prs):
    s = new(prs, 10)
    head(s, "Riesgos y control.", "Curva acumulada, en miles de USD. El escenario se corta en la semana 16")
    left, top, width, height = 1.15, 1.7, 7.6, 3.7
    top_v = 1491

    def xy(week, value):
        return (left + width * week / 44, top + height * (1 - value / top_v))

    for week in (0, 8, 16, 24, 32, 40, 44):
        x, _ = xy(week, 0)
        rect(s, x, top, 0.01, height, LINE)
        box(s, x - 0.28, top + height + 0.04, 0.6, 0.22, [T(str(week), 11, MUTED)], PP_ALIGN.CENTER)
    for value in (0, 400, 800, 1200, 1491):
        _, y = xy(0, value)
        rect(s, left, y, width, 0.008, LINE)
        label = "1 491" if value == 1491 else str(value)
        box(s, 0.35, y - 0.12, 0.75, 0.24, [T(label, 11, COPPER if value == 1491 else MUTED)], PP_ALIGN.RIGHT)
    x16, _ = xy(16, 0)
    rect(s, x16, top, 0.012, height, COPPER)
    box(s, x16 + 0.08, top + 0.02, 1.3, 0.24, [T("Semana 16", 11, COPPER, True)])
    pv = [0, 16, 38, 459, 876, 966, 1024, 1105, 1197, 1408, 1470, 1491]
    ev = [0, 16, 38, 459, 636]
    _line(s, [xy(w, v) for w, v in zip(range(0, 48, 4), pv)], NAVY, 1.75)
    _line(s, [xy(w, v) for w, v in zip(range(0, 20, 4), ev)], COPPER, 1.75)
    _line(s, [xy(w, v) for w, v in zip(range(0, 20, 4), ev)], RGBColor(0xE0, 0xB0, 0x86), 1.25, dashed=True)
    box(s, xy(44, 1491)[0] + 0.08, xy(44, 1491)[1] - 0.12, 0.5, 0.24, [T("PV", 12, NAVY, True)])
    box(s, xy(16, 636)[0] + 0.1, xy(16, 760)[1], 0.5, 0.22, [T("EV", 12, COPPER, True)])
    box(s, xy(16, 636)[0] + 0.1, xy(16, 500)[1], 0.5, 0.22, [T("AC", 12, RGBColor(0xA0, 0x68, 0x30))])
    kpis = [("1,00", "CPI", COPPER), ("0,726", "SPI", NAVY), ("48", "semana leída", BURG)]
    y = 1.85
    for num, label, color in kpis:
        box(s, 10.15, y, 2.4, 0.42, [T(num, 26, color, True, SERIF)])
        box(s, 10.15, y + 0.42, 2.4, 0.28, [T(label, 12, MUTED)])
        y += 1.05
    box(s, 0.72, 5.85, 11.8, 0.7, [T(
        "PV es la línea base y llega a 1 491. EV y AC se cortan en 636: no se pagó la mitad no entregada. La semana 48 no reemplaza la línea base.",
        14, MUTED,
    )])


def s_calidad(prs):
    s = new(prs, 11)
    head(s, "Calidad, TDR y SLA.", "Un caso fallido bloquea la salida")
    rect(s, 1.15, 2.15, 10.7, 0.015, LINE)
    points = [(1.15, "20", "Sesión"), (3.7, "23", "Servicio"), (6.25, "24", "Consulta"), (8.8, "32", "Simulación"), (11.35, "40", "Doce casos")]
    for x, week, what in points:
        oval(s, x, 2.16, 0.16, COPPER)
        box(s, x - 0.7, 1.55, 1.4, 0.35, [T(week, 16, NAVY, True)], PP_ALIGN.CENTER)
        box(s, x - 0.85, 2.35, 1.7, 0.35, [T(what, 12, MUTED)], PP_ALIGN.CENTER)
    nums = [("99,5 %", "propuesta", COPPER), ("Cero", "entrenamiento", NAVY), ("Cero", "casos fallidos", NAVY), ("1 hora", "propuesta", COPPER)]
    for i, (num, label, color) in enumerate(nums):
        x = 0.72 + i * 3.05
        rect(s, x, 3.15, 2.85, 1.55, WHITE, LINE, 0.75, 0.06)
        box(s, x, 3.4, 2.85, 0.55, [T(num, 26, color, True, SERIF)], PP_ALIGN.CENTER)
        box(s, x, 4.05, 2.85, 0.35, [T(label, 13, MUTED)], PP_ALIGN.CENTER)
    box(s, 0.72, 5.05, 11.6, 0.5, [T(
        "Se paga con los USD 360 000. El 99,5 % no salva un caso fallido.", 15, MUTED,
    )])


def s_cierre(prs):
    s = new(prs, 12)
    head(s, "Transferencia y cierre.", "La semana 44 no abre otro presupuesto")
    rect(s, 1.9, 2.35, 9.2, 0.018, COPPER)
    steps = [("24", "Consulta", "Conducta y CISO"), ("32", "Simulación", "Conducta"), ("40", "Doce casos", "Tres firmas"), ("44", "Traspaso", "El equipo se libera")]
    for i, (week, title, who) in enumerate(steps):
        x = 1.9 + i * 3.05
        oval(s, x, 2.36, 0.16, COPPER)
        box(s, x - 0.7, 1.7, 1.4, 0.4, [T(week, 20, COPPER, True, SERIF)], PP_ALIGN.CENTER)
        rect(s, x - 1.15, 2.7, 2.3, 1.45, WHITE, LINE, 0.75, 0.06)
        box(s, x - 1.15, 2.95, 2.3, 0.4, [T(title, 15, NAVY, True)], PP_ALIGN.CENTER)
        box(s, x - 1.05, 3.4, 2.1, 0.5, [T(who, 13, MUTED)], PP_ALIGN.CENTER)
    box(s, 0.72, 4.5, 11.6, 0.6, [T(
        "El soporte sale del OPEX. Yape queda en una decisión. La contingencia no usada sigue sin asignar.",
        15, MUTED,
    )])


def s_lecturas(prs):
    s = new(prs, 13)
    head(s, "Lo que este expediente sostiene.", "Tres lecturas")
    cards = [
        ("24  →  40", "Consulta en la 24", "Doce casos en la 40"),
        ("Dos tableros", "Compromiso y pull", "El tope es de la columna"),
        ("Tres firmas", "Consulta en la 24", "Simulación en la 32"),
    ]
    for i, (title, a, b) in enumerate(cards):
        x = 0.72 + i * 4.05
        rect(s, x, 1.8, 3.85, 3.3, WHITE, LINE, 0.75, 0.06)
        rect(s, x, 1.8, 3.85, 0.06, COPPER)
        box(s, x + 0.15, 2.15, 3.55, 0.7, [T(title, 20, COPPER, True, SERIF)], PP_ALIGN.CENTER)
        box(s, x + 0.2, 3.15, 3.45, 0.5, [T(a, 15, NAVY)], PP_ALIGN.CENTER)
        box(s, x + 0.2, 3.75, 3.45, 0.5, [T(b, 15, MUTED)], PP_ALIGN.CENTER)
    box(s, 0.72, 5.4, 11.6, 0.45, [T(
        "La semana 48 es la lectura. La línea base sigue en la semana 44.", 15, MUTED,
    )])


if __name__ == "__main__":
    build()
    print(OUT)
