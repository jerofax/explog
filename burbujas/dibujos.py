#!/usr/bin/env python3
"""Dibujos de la presentación «Teoría geométrica de las burbujas (medida)».

Cada dibujo se genera como SVG con las clases de la plantilla (los colores salen
de las variables CSS, así que cambian con ella) y se inserta en index.html entre
dos marcas:

    <!-- dibujo:nombre -->  …  <!-- /dibujo:nombre -->

Uso, desde cualquier carpeta:
    python presentaciones/teoria-geometrica-burbujas/dibujos.py

Solo usa la biblioteca estándar. Después de correrlo hay que volver a exportar.
"""
import math
import re
import sys
from pathlib import Path

INDICE = Path(__file__).resolve().parent / "index.html"
GR = math.pi / 180


# ── Utilidades ────────────────────────────────────────────────────────────
def n(v):
    s = f"{v:.1f}"
    if s.endswith(".0"):
        s = s[:-2]
    return "0" if s == "-0" else s


def pt(p):
    return f"{n(p[0])} {n(p[1])}"


def ruta(pts, cerrar=False):
    return "M" + " L".join(pt(p) for p in pts) + (" Z" if cerrar else "")


def linspace(a, b, k):
    return [a + (b - a) * i / (k - 1) for i in range(k)]


def svg(aria, w, h, cuerpo, extra=""):
    return (f'<svg class="diagrama" viewBox="0 0 {w} {h}" role="img" aria-label="{aria}"{extra}>\n'
            + "\n".join(cuerpo) + "\n</svg>")


def texto(x, y, contenido, clase="", tam=30, ancla="middle", extra=""):
    c = f' class="{clase}"' if clase else ""
    return f'<text{c} x="{n(x)}" y="{n(y)}" font-size="{tam}" text-anchor="{ancla}"{extra}>{contenido}</text>'


def area(q):
    s = 0.0
    for i in range(len(q)):
        x1, y1 = q[i]
        x2, y2 = q[(i + 1) % len(q)]
        s += x1 * y2 - x2 * y1
    return s / 2


def dentro(p, q):
    x, y = p
    c = False
    for i in range(len(q)):
        x1, y1 = q[i]
        x2, y2 = q[(i + 1) % len(q)]
        if (y1 > y) != (y2 > y):
            if x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                c = not c
    return c


def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def suma(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def esc(a, k): return (a[0] * k, a[1] * k, a[2] * k)
def cruz(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def norma(a): return math.sqrt(a[0] ** 2 + a[1] ** 2 + a[2] ** 2)
def unit(a): return esc(a, 1 / norma(a))


class Camara:
    """Proyección ortográfica: x a la derecha, y hacia arriba, z hacia quien mira.
    Primero gira alrededor del eje vertical (azimut) y después inclina la escena
    para verla un poco desde arriba (lo de atrás sube en la pantalla)."""

    def __init__(self, cx, cy, escala, azimut=0.0, inclinacion=25.0):
        self.cx, self.cy, self.s = cx, cy, escala
        self.ca, self.sa = math.cos(azimut * GR), math.sin(azimut * GR)
        self.ct, self.st = math.cos(inclinacion * GR), math.sin(inclinacion * GR)

    def rot(self, p):
        x, y, z = p
        x, z = x * self.ca + z * self.sa, -x * self.sa + z * self.ca
        return x, y * self.ct - z * self.st, y * self.st + z * self.ct

    def __call__(self, p):
        x, y, _ = self.rot(p)
        return (self.cx + self.s * x, self.cy - self.s * y)

    def prof(self, p):
        """Profundidad: mayor es más cerca de quien mira."""
        return self.rot(p)[2]


def tramos(pts3, cam, centro=0.0):
    """Parte una curva 3D en tramos de adelante y de atrás según la profundidad."""
    res, actual, estado = [], [], None
    for p in pts3:
        d = cam.prof(p) >= centro
        q = cam(p)
        if estado is None:
            estado = d
        actual.append(q)
        if d != estado:
            res.append((estado, actual))
            actual, estado = [q], d
    if len(actual) > 1:
        res.append((estado, actual))
    return res


def curva_3d(pts3, cam, color, ancho=3, atras=True):
    out = []
    for delante, pts in tramos(pts3, cam):
        if delante:
            out.append(f'<path class="trazo t-{color}" style="stroke-width: {ancho}" d="{ruta(pts)}"/>')
        elif atras:
            out.append(f'<path class="trazo t-{color} detras" style="stroke-width: {max(2, ancho - 1)}" d="{ruta(pts)}"/>')
    return out


# ── 1. Esfera: curvatura media ────────────────────────────────────────────
def esfera():
    W, H = 820, 680
    cx, cy, R = 410, 372, 250
    cam = Camara(cx, cy, R, azimut=0, inclinacion=16)
    c = []
    c.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" style="fill: var(--superficie); stroke: var(--tinta-apagada); stroke-width: 2.5"/>')
    ecuador = [(math.cos(t), 0, math.sin(t)) for t in linspace(0, 2 * math.pi, 181)]
    c += curva_3d(ecuador, cam, "tenue", 2)

    def meridiano(beta):
        b = beta * GR
        return [(math.cos(t) * math.cos(b), math.sin(t), math.cos(t) * math.sin(b)) for t in linspace(-math.pi, math.pi, 181)]

    # Radio
    a = 32 * GR
    q = (cx + R * math.cos(a), cy + R * math.sin(a))
    c.append(f'<path class="trazo t-tinta" style="stroke-dasharray: 8 8" d="M{cx} {cy} L{pt(q)}"/>')
    c.append(f'<circle cx="{cx}" cy="{cy}" r="5" style="fill: var(--tinta-apagada)"/>')
    c.append(texto((cx + q[0]) / 2 + 6, (cy + q[1]) / 2 - 14, "r", "m", 36))

    # Primer corte normal
    g1 = ['<g data-paso="1" data-efecto="aparecer">']
    g1 += curva_3d(meridiano(38), cam, "morado", 4.5)
    p1 = cam((math.cos(0.42) * math.cos(38 * GR), math.sin(0.42), math.cos(0.42) * math.sin(38 * GR)))
    g1.append(f'<path class="trazo t-tenue" d="M{pt(p1)} L{n(cx + R + 18)} {n(cy - 150)}"/>')
    g1.append(texto(cx + R + 24, cy - 140, 'κ<tspan class="r" font-size="24" dy="8">1</tspan><tspan class="r" dy="-8"> = 1/</tspan>r', "m tx-morado", 36, "start"))
    g1.append("</g>")
    # Segundo corte normal
    g2 = ['<g data-paso="2" data-efecto="aparecer">']
    g2 += curva_3d(meridiano(128), cam, "azul", 4.5)
    p2 = cam((math.cos(0.42) * math.cos(128 * GR), math.sin(0.42), math.cos(0.42) * math.sin(128 * GR)))
    g2.append(f'<path class="trazo t-tenue" d="M{pt(p2)} L{n(cx - R - 18)} {n(cy - 150)}"/>')
    g2.append(texto(cx - R - 24, cy - 140, 'κ<tspan class="r" font-size="24" dy="8">2</tspan><tspan class="r" dy="-8"> = 1/</tspan>r', "m tx-azul", 36, "end"))
    g2.append("</g>")
    c += g1 + g2

    # Normal en el polo
    polo, punta = cam((0, 1, 0)), cam((0, 1.4, 0))
    c.append(f'<path class="trazo t-tinta" style="stroke-width: 3" marker-end="url(#fl-tinta)" d="M{pt(polo)} L{pt(punta)}"/>')
    c.append(f'<circle cx="{n(polo[0])}" cy="{n(polo[1])}" r="7" style="fill: var(--tinta)"/>')
    c.append(texto(punta[0] + 22, punta[1] + 30, "N", "m", 34, "start"))
    return svg("Esfera de radio r con dos cortes normales; en ambos la curvatura es 1/r", W, H, c)


# ── 2. La crisis: superficies suaves que se acercan a una Y ───────────────
def trebol(a, p, m=240, L=1.0):
    pts = []
    for i in range(m):
        th = 2 * math.pi * i / m
        r = a + (L - a) * ((1 + math.cos(3 * (th - 90 * GR))) / 2) ** p
        pts.append((r * math.cos(th), r * math.sin(th)))
    return pts


def tubo(cam, seccion, alto, color="morado"):
    """Cilindro vertical sobre una curva cerrada, con las líneas ocultas quitadas."""
    m = len(seccion)
    P0 = [(x, 0.0, z) for x, z in seccion]
    P1 = [(x, alto, z) for x, z in seccion]
    B, T = [cam(p) for p in P0], [cam(p) for p in P1]
    quads, prof = [], []
    for i in range(m):
        j = (i + 1) % m
        q = [B[i], B[j], T[j], T[i]]
        if area(q) < 0:
            q.reverse()
        quads.append(q)
        prof.append(sum(cam.prof(p) for p in (P0[i], P0[j], P1[i], P1[j])) / 4)

    def visible(p2, d, i):
        for k, q in enumerate(quads):
            if min(abs(k - i), m - abs(k - i)) <= 2:
                continue
            if prof[k] > d + 0.02 and dentro(p2, q):
                return False
        return True

    out = [f'<path style="fill: var(--{color}-tinte)" d="{" ".join(ruta(q, True) for q in quads)}"/>']
    # Borde de abajo: solo lo que se ve
    vis = [visible(B[i], cam.prof(P0[i]), i) for i in range(m)]
    inicio = next((i for i in range(m) if not vis[i]), None)
    if inicio is None:
        out.append(f'<path class="trazo t-{color}" style="stroke-width: 2.5" d="{ruta(B, True)}"/>')
    else:
        tramo = []
        for k in range(1, m + 2):
            i = (inicio + k) % m
            if vis[i]:
                tramo.append(B[i])
            else:
                if len(tramo) > 1:
                    out.append(f'<path class="trazo t-{color}" style="stroke-width: 2.5" d="{ruta(tramo)}"/>')
                tramo = []
    # Contornos verticales
    for i in range(m):
        a, b, c = B[i - 1][0], B[i][0], B[(i + 1) % m][0]
        if (b - a) * (c - b) < 0:
            medio = ((B[i][0] + T[i][0]) / 2, (B[i][1] + T[i][1]) / 2)
            dmed = (cam.prof(P0[i]) + cam.prof(P1[i])) / 2
            if vis[i] and visible(medio, dmed, i):
                out.append(f'<path class="trazo t-{color}" style="stroke-width: 2.5" d="M{pt(B[i])} L{pt(T[i])}"/>')
    # Borde de arriba, entero
    out.append(f'<path class="trazo t-{color}" style="stroke-width: 2.5" d="{ruta(T, True)}"/>')
    return out


def laminas(cam, angulos, alto, L=1.0, opaco=True, color="morado"):
    """Láminas verticales que salen de una arista común (el eje vertical)."""
    items = []
    for th in angulos:
        d = (L * math.cos(th * GR), 0, L * math.sin(th * GR))
        q3 = [(0, 0, 0), d, (d[0], alto, d[2]), (0, alto, 0)]
        prof = sum(cam.prof(p) for p in q3) / 4
        estilo = (f"fill: var(--{color}-tinte)" if opaco else f"fill: var(--{color}); fill-opacity: 0.16")
        items.append((prof, f'<path style="{estilo}; stroke: var(--{color}); stroke-width: 2.5; stroke-linejoin: round" d="{ruta([cam(p) for p in q3], True)}"/>'))
    return [s for _, s in sorted(items)]


def crisis():
    W, H = 1728, 510
    alto = 1.15
    c = []
    parametros = [(0.42, 1.3), (0.2, 5), (0.08, 24)]
    for k in range(4):
        cx = 216 + 432 * k
        cam = Camara(cx, 330, 172, azimut=22, inclinacion=28)
        if k < 3:
            a, p = parametros[k]
            c += tubo(cam, trebol(a, p), alto)
            c.append(texto(cx, 492, "suave", "mono", 26))
        else:
            c += laminas(cam, (90, 210, 330), alto)
            b, t = cam((0, 0, 0)), cam((0, alto, 0))
            c.append(f'<path class="trazo t-fuerte-amarillo" style="stroke-width: 7" d="M{pt(b)} L{pt(t)}"/>')
            c.append(f'<path class="trazo t-tenue" d="M{n(t[0] + 8)} {n(t[1] + 30)} L{n(cx + 150)} {n(t[1] - 20)}"/>')
            c.append(texto(cx + 156, t[1] - 26, "arista", "mono tx-amarillo", 26, "start"))
            c.append(texto(cx, 492, "el límite", "mono tx-amarillo", 26))
        if k < 3:
            x = 432 * (k + 1)
            c.append(f'<path class="trazo t-tenue" style="stroke-width: 3" marker-end="url(#fl-tenue)" d="M{x - 34} 270 L{x + 26} 270"/>')
    return svg("Tres superficies suaves, cada vez más parecidas a una Y de tres láminas, y al final la Y con su arista", W, H, c)


# ── 3. Hausdorff: la película del cubo cubierta con bolitas ───────────────
def cubo_bolitas():
    W, H = 860, 480
    c = []
    for k, (nl, etiqueta) in enumerate([(4, 'bolitas de diámetro <tspan class="m">δ</tspan>'),
                                        (8, 'diámetro <tspan class="m">δ</tspan><tspan class="r">/2</tspan>')]):
        x0, y0, L = 30 + 430 * k, 22, 380
        g = [f'<g data-paso data-efecto="aparecer">' if k else "<g>"]
        g.append(f'<rect x="{x0}" y="{y0}" width="{L}" height="{L}" style="fill: var(--morado-tinte)"/>')
        s = L / nl
        r = s * 0.72
        g.append(f'<clipPath id="recorte-cubo-{k}"><rect x="{x0}" y="{y0}" width="{L}" height="{L}"/></clipPath>')
        g.append(f'<g clip-path="url(#recorte-cubo-{k})">')
        for i in range(nl):
            for j in range(nl):
                g.append(f'<circle cx="{n(x0 + (i + 0.5) * s)}" cy="{n(y0 + (j + 0.5) * s)}" r="{n(r)}" style="fill: var(--azul); fill-opacity: 0.06; stroke: var(--azul); stroke-width: 1.6"/>')
        g.append('</g>')
        a = L * 0.35
        ext = [(x0, y0), (x0 + L, y0), (x0 + L, y0 + L), (x0, y0 + L)]
        cxm, cym = x0 + L / 2, y0 + L / 2
        intr = [(cxm - a / 2, cym - a / 2), (cxm + a / 2, cym - a / 2), (cxm + a / 2, cym + a / 2), (cxm - a / 2, cym + a / 2)]
        g.append(f'<path class="trazo t-morado" style="stroke-width: 3.5" d="{ruta(ext, True)} {ruta(intr, True)} '
                 + " ".join(f"M{pt(p)} L{pt(q)}" for p, q in zip(intr, ext)) + '"/>')
        g.append(texto(x0 + L / 2, y0 + L + 56, etiqueta, "", 30))
        g.append("</g>")
        c += g
    return svg("La película del cubo vista de frente, cubierta con bolitas grandes y luego con bolitas más pequeñas", W, H, c)


# ── 4. La escalera que se acerca a la diagonal ────────────────────────────
def escalera():
    W, H = 1728, 470
    c = []
    L = 300
    for k, pasos in enumerate((2, 4, 8, 0)):
        x0, y0 = 66 + 432 * k, 30
        g = [f'<g data-paso data-efecto="aparecer">' if k else "<g>"]
        g.append(f'<rect x="{x0}" y="{y0}" width="{L}" height="{L}" style="fill: none; stroke: var(--linea-fuerte); stroke-width: 2"/>')
        diag = f"M{x0} {y0 + L} L{x0 + L} {y0}"
        if pasos:
            g.append(f'<path class="trazo t-tenue" style="stroke-dasharray: 8 8" d="{diag}"/>')
            s = L / pasos
            pts = [(x0, y0 + L)]
            for i in range(pasos):
                x, y = pts[-1]
                pts += [(x + s, y), (x + s, y - s)]
            g.append(f'<path class="trazo t-morado" style="stroke-width: 6" d="{ruta(pts)}"/>')
            g.append(texto(x0 + L / 2, y0 + L + 62, 'mide <tspan class="r">2</tspan>', "", 34))
        else:
            g.append(f'<path class="trazo t-verde" style="stroke-width: 7" d="{diag}"/>')
            g.append(texto(x0 + L / 2, y0 + L + 62, 'mide <tspan class="r">√2 ≈ 1.41</tspan>', "tx-verde", 34))
        g.append(texto(x0 + L / 2, y0 + L + 104, f"{pasos} escalones" if pasos else "la diagonal", "mono", 24))
        g.append("</g>")
        c += g
    return svg("Escaleras de 2, 4 y 8 escalones dentro de un cuadrado de lado 1, todas de longitud 2, y la diagonal, de longitud raíz de 2", W, H, c)


# ── 5. La superficie como máquina de flujos, y su borde (Stokes) ──────────
def domo(x, z):
    return 0.3 * (1 - x * x - z * z)


def parche(cam, color="morado", rejilla=True):
    borde = [(math.cos(t), 0.0, math.sin(t)) for t in linspace(0, 2 * math.pi, 121)]
    out = [f'<path style="fill: var(--{color}-tinte); fill-opacity: 0.92; stroke: var(--{color}); stroke-width: 3" d="{ruta([cam(p) for p in borde], True)}"/>']
    if rejilla:
        lineas = []
        for rho in (0.38, 0.72):
            lineas.append(ruta([cam((rho * math.cos(t), domo(rho * math.cos(t), rho * math.sin(t)), rho * math.sin(t))) for t in linspace(0, 2 * math.pi, 90)], True))
        for phi in range(0, 180, 30):
            u, v = math.cos(phi * GR), math.sin(phi * GR)
            lineas.append(ruta([cam((s * u, domo(s * u, s * v), s * v)) for s in linspace(-1, 1, 40)]))
        out.append(f'<path class="trazo t-morado" style="stroke-width: 1.4; opacity: 0.45" d="{" ".join(lineas)}"/>')
    return out


def flujo():
    W, H = 1728, 560
    c = []
    cam = Camara(480, 300, 290, azimut=30, inclinacion=32)
    puntos = sorted([(x, z) for x in (-0.5, 0, 0.5) for z in (-0.5, 0, 0.5)], key=lambda p: p[1])
    for x, z in puntos:  # parte de abajo de cada flecha, tapada por la superficie
        c.append(f'<path class="trazo t-azul" style="stroke-width: 3; opacity: 0.4" d="M{pt(cam((x, -0.55, z)))} L{pt(cam((x, domo(x, z), z)))}"/>')
    c += parche(cam)
    for x, z in puntos:
        a, b = cam((x, domo(x, z), z)), cam((x, domo(x, z) + 0.72, z))
        c.append(f'<path class="trazo t-azul" style="stroke-width: 3.5" marker-end="url(#fl-azul)" d="M{pt(a)} L{pt(b)}"/>')
        c.append(f'<circle cx="{n(a[0])}" cy="{n(a[1])}" r="5" style="fill: var(--azul)"/>')
    tope = cam((0.5, domo(0.5, -0.5) + 0.72, -0.5))
    c.append(texto(tope[0] + 18, tope[1] + 8, "campo", "mono tx-azul", 26, "start"))
    # Etiqueta del flujo
    bx, by = 840, 40
    c.append(f'<rect x="{bx}" y="{by}" width="250" height="74" rx="14" style="fill: var(--superficie); stroke: var(--linea-fuerte); stroke-width: 2"/>')
    c.append(texto(bx + 125, by + 49, "flujo = 3.7", "mono", 36, extra=' style="fill: var(--tinta); font-weight: 600"'))
    c.append(f'<path class="trazo t-tenue" d="M{bx} {by + 60} L{pt(cam((0.62, domo(0.62, 0.1), 0.1)))}"/>')
    # Borde, por Stokes
    g = ['<g data-paso data-efecto="aparecer">']
    cam2 = Camara(1395, 300, 215, azimut=30, inclinacion=32)
    g += parche(cam2)
    for a0, a1 in ((100, 10), (-20, -110), (-140, -230)):  # sentido positivo visto desde arriba
        arco = [cam2((math.cos(t * GR), 0, math.sin(t * GR))) for t in linspace(a0, a1, 24)]
        g.append(f'<path class="trazo t-verde" style="stroke-width: 6" marker-end="url(#fl-verde)" d="{ruta(arco)}"/>')
    b = cam2((math.cos(60 * GR), 0, math.sin(60 * GR)))
    g.append(texto(b[0], b[1] + 52, "borde", "mono tx-verde", 26))
    g.append("</g>")
    c += g
    return svg("Una superficie atravesada por las flechas de un campo, con flujo 3.7; al lado, su borde recorrido por una flecha", W, H, c)


# ── 6. La banda de Möbius y sus normales ──────────────────────────────────
def mobius():
    W, H = 1300, 640
    cam = Camara(720, 320, 370, azimut=-18, inclinacion=30)
    w = 0.36

    def X(u, v):
        return ((1 + v * math.cos(u / 2)) * math.cos(u), v * math.sin(u / 2), (1 + v * math.cos(u / 2)) * math.sin(u))

    def N(u):
        return (-math.cos(u) * math.sin(u / 2), math.cos(u / 2), -math.sin(u) * math.sin(u / 2))

    items = []
    nu, nv = 120, 4
    us = linspace(0, 2 * math.pi, nu + 1)
    vs = linspace(-w, w, nv + 1)
    for i in range(nu):
        for j in range(nv):
            q3 = [X(us[i], vs[j]), X(us[i + 1], vs[j]), X(us[i + 1], vs[j + 1]), X(us[i], vs[j + 1])]
            r3 = [cam.rot(p) for p in q3]
            nn = cruz(sub(r3[2], r3[0]), sub(r3[3], r3[1]))
            frente = abs(nn[2]) / (norma(nn) or 1)
            nivel = min(7, int((1 - frente) * 8))
            prof = sum(p[2] for p in r3) / 4
            items.append((prof, f'<path class="mb{nivel}" d="{ruta([cam(p) for p in q3], True)}"/>'))
    # Borde de la banda
    for v in (-w, w):
        for i in range(nu):
            a, b = X(us[i], v), X(us[i + 1], v)
            prof = (cam.prof(a) + cam.prof(b)) / 2 + 0.004
            items.append((prof, f'<path class="trazo t-morado" style="stroke-width: 2.5" d="M{pt(cam(a))} L{pt(cam(b))}"/>'))
    # Recorrido por la línea central, desde u0 hasta u0 + 2π
    u0 = math.pi
    for i in range(96):
        a = X(u0 + 2 * math.pi * i / 96, 0)
        b = X(u0 + 2 * math.pi * (i + 1) / 96, 0)
        if i % 2 == 0:
            prof = (cam.prof(a) + cam.prof(b)) / 2 + 0.006
            items.append((prof, f'<path class="trazo t-tinta" style="stroke-width: 2.5" d="M{pt(cam(a))} L{pt(cam(b))}"/>'))
    # Normales
    largo = 0.4
    for k in range(0, 9, 2):
        u = u0 + k * math.pi / 4
        p = X(u, 0)
        q = suma(p, esc(N(u), largo))
        if k == 0:
            clase, ancho, marca, extra = "t-verde", 6, "fl-verde", 1.0
        elif k == 8:
            clase, ancho, marca, extra = "t-fuerte-amarillo", 6, "fl-amarillo", 1.0
        else:
            clase, ancho, marca, extra = "t-tinta", 3, "fl-tinta", 0.03
        prof = cam.prof(p) + extra
        items.append((prof, f'<path class="trazo {clase}" style="stroke-width: {ancho}" marker-end="url(#{marca})" d="M{pt(cam(p))} L{pt(cam(q))}"/>'))
    c = [s for _, s in sorted(items, key=lambda t: t[0])]
    p0 = cam(X(u0, 0))
    adentro = cam(suma(X(u0, 0), esc(N(u0), largo)))
    afuera = cam(suma(X(u0, 0), esc(N(u0 + 2 * math.pi), largo)))
    c.append(f'<circle cx="{n(p0[0])}" cy="{n(p0[1])}" r="8" style="fill: var(--tinta)"/>')
    c.append(texto(adentro[0], adentro[1] + 46, "al salir", "mono tx-verde", 28))
    c.append(texto(afuera[0] - 14, afuera[1] + 50, "después de", "mono tx-amarillo", 28, "end"))
    c.append(texto(afuera[0] - 14, afuera[1] + 84, "una vuelta", "mono tx-amarillo", 28, "end"))
    return svg("Banda de Möbius: la normal que sale hacia adentro, después de dar la vuelta, apunta hacia afuera", W, H, c)


# ── 7. Taylor: los tres tipos de puntos ───────────────────────────────────
def taylor():
    W, H = 1728, 500
    alto = 1.2
    c = []
    # Plano
    cam = Camara(288, 330, 165, azimut=22, inclinacion=25)
    q3 = [(-1.1, 0, 0), (1.1, 0, 0), (1.1, alto, 0), (-1.1, alto, 0)]
    c.append(f'<path style="fill: var(--morado); fill-opacity: 0.16; stroke: var(--morado); stroke-width: 2.5; stroke-linejoin: round" d="{ruta([cam(p) for p in q3], True)}"/>')
    c.append(texto(288, 488, "Plano", "", 44, extra=' font-weight="600"'))
    # Y
    cam = Camara(864, 330, 165, azimut=22, inclinacion=25)
    c += laminas(cam, (90, 210, 330), alto, opaco=False)
    b, t = cam((0, 0, 0)), cam((0, alto, 0))
    c.append(f'<path class="trazo t-fuerte-amarillo" style="stroke-width: 6" d="M{pt(b)} L{pt(t)}"/>')
    for a0 in (90, 210, 330):
        arco = [cam((0.3 * math.cos(a * GR), alto, 0.3 * math.sin(a * GR))) for a in linspace(a0 + 8, a0 + 112, 30)]
        c.append(f'<path class="trazo t-morado" style="stroke-width: 2.5" d="{ruta(arco)}"/>')
    e = cam((0.62 * math.cos(270 * GR), alto, 0.62 * math.sin(270 * GR)))
    c.append(texto(e[0], e[1] - 6, "120°", "r", 40))
    c.append(texto(864, 488, "Y: tres láminas a 120°", "", 44, extra=' font-weight="600"'))
    # T: el cono sobre las aristas del tetraedro
    cam = Camara(1440, 225, 185, azimut=18, inclinacion=18)
    rr = math.sqrt(8 / 9)
    V = [(0, 1, 0)] + [(rr * math.cos(a * GR), -1 / 3, rr * math.sin(a * GR)) for a in (90, 210, 330)]
    for i in range(4):
        for j in range(i + 1, 4):
            c.append(f'<path class="trazo t-tenue" style="stroke-dasharray: 6 8; stroke-width: 1.5" d="M{pt(cam(V[i]))} L{pt(cam(V[j]))}"/>')
    items = []
    O = (0, 0, 0)
    for i in range(4):
        for j in range(i + 1, 4):
            tri = [O, V[i], V[j]]
            prof = sum(cam.prof(p) for p in tri) / 3
            items.append((prof, f'<path style="fill: var(--morado); fill-opacity: 0.13; stroke: var(--morado); stroke-width: 1.5; stroke-linejoin: round" d="{ruta([cam(p) for p in tri], True)}"/>'))
    for v in V:
        prof = cam.prof(esc(v, 0.5)) + 0.01
        items.append((prof, f'<path class="trazo t-fuerte-amarillo" style="stroke-width: 5" d="M{pt(cam(O))} L{pt(cam(v))}"/>'))
    c += [s for _, s in sorted(items, key=lambda t: t[0])]
    # Ángulo entre dos de las curvas
    a, b = unit(V[0]), unit(V[1])
    ang = math.acos(a[0] * b[0] + a[1] * b[1] + a[2] * b[2])
    arco = []
    for s in linspace(0, 1, 30):
        w1, w2 = math.sin((1 - s) * ang) / math.sin(ang), math.sin(s * ang) / math.sin(ang)
        arco.append(cam(esc(suma(esc(a, w1), esc(b, w2)), 0.32)))
    c.append(f'<path class="trazo t-morado" style="stroke-width: 3" d="{ruta(arco)}"/>')
    medio = unit(suma(a, b))
    e = cam(esc(medio, 0.62))
    c.append(texto(e[0] + 10, e[1], "109.47°", "r", 40, "start"))
    o = cam(O)
    c.append(f'<circle cx="{n(o[0])}" cy="{n(o[1])}" r="7" style="fill: var(--tinta)"/>')
    c.append(texto(1440, 488, "T: cuatro curvas a 109.47°", "", 44, extra=' font-weight="600"'))
    return svg("Los tres tipos de puntos de Taylor: un plano; tres láminas que se juntan a 120 grados; cuatro curvas que se juntan a 109.47 grados en el centro de un tetraedro", W, H, c, extra=' style="flex: 1 1 0; min-height: 0; width: 100%"')


# ── Tetraedro: película en el marco (diapositiva de las leyes de Plateau) ──
def tetraedro():
    W, H = 640, 600
    cam = Camara(320, 360, 250, azimut=20, inclinacion=16)
    rr = math.sqrt(8 / 9)
    V = [(0, 1, 0)] + [(rr * math.cos(a * GR), -1 / 3, rr * math.sin(a * GR)) for a in (90, 210, 330)]
    O = (0, 0, 0)
    items = []
    for i in range(4):
        for j in range(i + 1, 4):
            tri = [O, V[i], V[j]]
            prof = sum(cam.prof(q) for q in tri) / 3
            items.append((prof, f'<path style="fill: var(--morado); fill-opacity: 0.14; stroke: var(--morado); stroke-width: 1.5; stroke-linejoin: round" d="{ruta([cam(q) for q in tri], True)}"/>'))
    for v in V:
        prof = cam.prof(esc(v, 0.5)) + 0.01
        items.append((prof, f'<path class="trazo t-fuerte-amarillo" style="stroke-width: 5" d="M{pt(cam(O))} L{pt(cam(v))}"/>'))
    for i in range(4):
        for j in range(i + 1, 4):
            prof = cam.prof(esc(suma(V[i], V[j]), 0.5)) + 0.02
            items.append((prof, f'<path class="trazo t-tinta" style="stroke-width: 6; stroke-linecap: round" d="M{pt(cam(V[i]))} L{pt(cam(V[j]))}"/>'))
    c = [t for _, t in sorted(items, key=lambda t: t[0])]
    o = cam(O)
    c.append(f'<circle cx="{n(o[0])}" cy="{n(o[1])}" r="8" style="fill: var(--tinta)"/>')
    return svg("Película de jabón en un marco de tetraedro: seis láminas triangulares que van de las aristas al centro, y cuatro curvas que se juntan en el centro", W, H, c)


# ── 8. Dobles burbujas ────────────────────────────────────────────────────
def doble(h, alfa):
    """Doble burbuja estándar plana con el eje en x: tres arcos que se juntan a
    120° en P = (0, h) y P' = (0, −h). Con alfa = 0 los volúmenes son iguales."""
    a = alfa * GR
    r1 = h / math.sin(60 * GR + a)
    x1 = r1 * math.cos(240 * GR + a)
    r2 = h / math.sin(60 * GR - a)
    x2 = r2 * math.cos(a - 60 * GR)
    t1 = math.atan2(h, -x1)
    chica = [(x1 + r1 * math.cos(t), r1 * math.sin(t)) for t in linspace(t1, 2 * math.pi - t1, 140)]
    t2 = math.atan2(h, -x2)
    grande = [(x2 + r2 * math.cos(t), r2 * math.sin(t)) for t in linspace(t2, -t2, 140)]
    if alfa == 0:
        pared = [(0, -h), (0, h)]
    else:
        r3 = h / math.sin(a)
        x3 = -r3 * math.cos(a)
        t3 = math.atan2(h, -x3)
        pared = [(x3 + r3 * math.cos(t), r3 * math.sin(t)) for t in linspace(-t3, t3, 60)]
    return {"chica": chica, "grande": grande, "pared": pared, "c1": (x1, r1), "c2": (x2, r2),
            "dirs": [(150 * GR + a), (30 * GR + a), (270 * GR + a)]}


def burbujas(d, mapa, h, union=True, brillo=True):
    out = []
    reg1 = [mapa(p) for p in d["chica"] + d["pared"]]
    reg2 = [mapa(p) for p in d["grande"] + d["pared"]]
    out.append(f'<path style="fill: var(--azul); fill-opacity: 0.13" d="{ruta(reg1, True)}"/>')
    out.append(f'<path style="fill: var(--verde); fill-opacity: 0.13" d="{ruta(reg2, True)}"/>')
    out.append(f'<path class="trazo t-tinta" style="stroke-width: 3" d="{ruta([mapa(p) for p in d["chica"]])} {ruta([mapa(p) for p in d["grande"]])} {ruta([mapa(p) for p in d["pared"]])}"/>')
    if brillo:
        for (x, r) in (d["c1"], d["c2"]):
            arco = [mapa((x + 0.72 * r * math.cos(t * GR), 0.72 * r * math.sin(t * GR))) for t in linspace(112, 150, 12)]
            out.append(f'<path class="trazo" style="stroke: var(--superficie); stroke-width: 8; opacity: 0.95" d="{ruta(arco)}"/>')
    if union:
        k = 0.26
        delante = [mapa((k * h * math.cos(t), h * math.sin(t))) for t in linspace(-90 * GR, 90 * GR, 50)]
        atras = [mapa((k * h * math.cos(t), h * math.sin(t))) for t in linspace(90 * GR, 270 * GR, 50)]
        out.append(f'<path class="trazo t-morado detras" style="stroke-width: 3" d="{ruta(atras)}"/>')
        out.append(f'<path class="trazo t-morado" style="stroke-width: 5" d="{ruta(delante)}"/>')
    return out


def dobles():
    W, H = 1728, 520
    h, cy = 140, 235
    c = []
    d = doble(h, 0)
    c += burbujas(d, lambda p: (432 + p[0], cy - p[1]), h)
    c.append(texto(432, 498, "Volúmenes iguales: la pared es plana", "", 32))
    d = doble(h, 20)
    x_min = d["c1"][0] - d["c1"][1]
    x_max = d["c2"][0] + d["c2"][1]
    cx = 1296 - (x_min + x_max) / 2
    c += burbujas(d, lambda p: (cx + p[0], cy - p[1]), h)
    c.append(texto(1296, 498, "Volúmenes distintos: se abomba hacia la grande", "", 32))
    return svg("Dos dobles burbujas: con volúmenes iguales la pared del medio es plana; con volúmenes distintos se abomba hacia la burbuja grande", W, H, c)


# ── 9. La idea de la prueba: estructura, simetría, inestabilidad ──────────
def vertical(d, W, H):
    """Mapa que pone el eje de la doble burbuja en vertical, la chica arriba."""
    x_min = d["c1"][0] - d["c1"][1]
    x_max = d["c2"][0] + d["c2"][1]
    cy = H / 2 - (x_min + x_max) / 2
    cx = W / 2
    return (lambda p: (cx + p[1], cy + p[0])), cx, cy


def prueba_estructura():
    W, H, h = 460, 420, 92
    d = doble(h, 20)
    mapa, cx, cy = vertical(d, W, H)
    c = burbujas(d, mapa, h, union=False)
    P = mapa((0, h))
    angs = sorted(math.atan2(math.cos(t), math.sin(t)) for t in d["dirs"])  # dirección en pantalla
    for i in range(3):
        a0, a1 = angs[i], angs[(i + 1) % 3] + (2 * math.pi if i == 2 else 0)
        arco = [(P[0] + 26 * math.cos(t), P[1] + 26 * math.sin(t)) for t in linspace(a0 + 0.12, a1 - 0.12, 16)]
        c.append(f'<path class="trazo t-morado" style="stroke-width: 3" d="{ruta(arco)}"/>')
    c.append(f'<circle cx="{n(P[0])}" cy="{n(P[1])}" r="6" style="fill: var(--morado-fuerte)"/>')
    c.append(texto(P[0] + 30, P[1] - 34, "120°", "r tx-morado", 30, "start"))
    return svg("Las tres paredes de la doble burbuja se juntan a 120 grados", W, H, c)


def prueba_simetria():
    W, H, h = 460, 420, 92
    d = doble(h, 20)
    mapa, cx, cy = vertical(d, W, H)
    c = burbujas(d, mapa, h)
    arriba = mapa((d["c1"][0] - d["c1"][1], 0))[1]
    abajo = mapa((d["c2"][0] + d["c2"][1], 0))[1]
    c.append(f'<path class="trazo t-tinta" style="stroke-width: 3; stroke-dasharray: 10 9" d="M{n(cx)} {n(arriba - 20)} L{n(cx)} {n(abajo + 16)}"/>')
    giro = [(cx + 46 * math.cos(t * GR), arriba - 4 + 12 * math.sin(t * GR)) for t in linspace(200, 480, 30)]
    c.append(f'<path class="trazo t-tinta" style="stroke-width: 2.5" marker-end="url(#fl-tinta)" d="{ruta(giro)}"/>')
    return svg("La doble burbuja es de revolución alrededor de un eje vertical punteado", W, H, c)


def prueba_inestabilidad():
    W, H = 460, 420
    cx, cy, R = 230, 210, 108
    c = []

    def anillo(t0, t1):
        pts = [(cx + 160 * math.cos(t * GR), cy + 44 * math.sin(t * GR)) for t in linspace(t0, t1, 60)]
        return (f'<path class="trazo" style="stroke: var(--tinta-apagada); stroke-width: 40; stroke-linecap: butt" d="{ruta(pts)}"/>'
                f'<path class="trazo" style="stroke: var(--verde-tinte); stroke-width: 35; stroke-linecap: butt" d="{ruta(pts)}"/>')
    c.append(anillo(180, 360))
    c.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" style="fill: var(--azul-tinte); stroke: var(--tinta-apagada); stroke-width: 3"/>')
    c.append(anillo(0, 180))
    arco = [(cx + 0.72 * R * math.cos(t * GR), cy - 0.72 * R * math.sin(t * GR)) for t in linspace(112, 150, 12)]
    c.append(f'<path class="trazo" style="stroke: var(--superficie); stroke-width: 8" d="{ruta(arco)}"/>')
    c.append(f'<path class="trazo t-fuerte-amarillo" style="stroke-width: 10" d="M70 60 L390 360 M390 60 L70 360"/>')
    return svg("Un impostor: una burbuja con un anillo alrededor, tachado", W, H, c)


DIBUJOS = {
    "esfera": esfera,
    "crisis": crisis,
    "cubo-bolitas": cubo_bolitas,
    "taylor": taylor,
    "dobles": dobles,
    "prueba-estructura": prueba_estructura,
    "prueba-simetria": prueba_simetria,
    "prueba-inestabilidad": prueba_inestabilidad,
}


def main():
    html = INDICE.read_text(encoding="utf-8")
    for nombre, funcion in DIBUJOS.items():
        patron = re.compile(rf"(<!-- dibujo:{re.escape(nombre)} -->).*?(<!-- /dibujo:{re.escape(nombre)} -->)", re.S)
        if not patron.search(html):
            print(f"Aviso: no está la marca del dibujo «{nombre}» en index.html", file=sys.stderr)
            continue
        html = patron.sub(lambda m: m.group(1) + "\n" + funcion() + "\n" + m.group(2), html)
    INDICE.write_text(html, encoding="utf-8", newline="\n")
    print(f"Listo: {len(DIBUJOS)} dibujos en {INDICE.name}")


if __name__ == "__main__":
    main()
