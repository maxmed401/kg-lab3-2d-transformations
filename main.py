"""КГ ЛР3 — геометричні перетворення 2D (варіант 1).

Послідовність: масштабування (1.2, 1.2) → обертання 30° → перенесення (30, 15).
"""

from __future__ import annotations

import math
import os

from PIL import Image, ImageDraw, ImageFont

FONT = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 18)
W = H = 800
CX, CY = 400, 400
S = 5.0

BASE = [(0, 0), (40, 0), (20, 30)]
DX, DY = 30, 15
SX, SY = 1.2, 1.2
ANGLE = 30.0
KX, KY = 0.3, 0.0


def mat_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def apply(matrix, pts):
    out = []
    for x, y in pts:
        nx = matrix[0][0] * x + matrix[0][1] * y + matrix[0][2]
        ny = matrix[1][0] * x + matrix[1][1] * y + matrix[1][2]
        out.append((nx, ny))
    return out


def T(dx, dy):
    return [[1, 0, dx], [0, 1, dy], [0, 0, 1]]


def S_matrix(sx, sy):
    return [[sx, 0, 0], [0, sy, 0], [0, 0, 1]]


def R(deg):
    a = math.radians(deg)
    return [[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]


def reflect_x():
    return [[1, 0, 0], [0, -1, 0], [0, 0, 1]]


def shear(kx, ky):
    return [[1, kx, 0], [ky, 1, 0], [0, 0, 1]]


def screen(p):
    return CX + p[0] * S, CY - p[1] * S


def canvas():
    img = Image.new("RGB", (W, H), (15, 23, 42))
    d = ImageDraw.Draw(img)
    for i in range(-80, 81, 10):
        x = CX + i * S
        y = CY - i * S
        d.line((x, 0, x, H), fill=(30, 41, 59))
        d.line((0, y, W, y), fill=(30, 41, 59))
    d.line((0, CY, W, CY), fill=(71, 85, 105), width=2)
    d.line((CX, 0, CX, H), fill=(71, 85, 105), width=2)
    return img, d


def poly(d, pts, color, width=2):
    d.polygon([screen(p) for p in pts], outline=color, width=width)


def main() -> None:
    os.makedirs("results", exist_ok=True)

    # Окрема демонстрація кожного перетворення
    img, d = canvas()
    ops = [
        ("початкова", BASE, (96, 165, 250)),
        ("перенесення", apply(T(DX, DY), BASE), (34, 197, 94)),
        ("масштабування", apply(S_matrix(SX, SY), BASE), (250, 204, 21)),
        ("обертання 30°", apply(R(ANGLE), BASE), (251, 146, 60)),
        ("віддзеркалення", apply(reflect_x(), BASE), (244, 114, 182)),
        ("зсув", apply(shear(KX, KY), BASE), (167, 139, 250)),
    ]
    y = 30
    for name, pts, color in ops:
        poly(d, pts, color, 3)
        d.text((20, y), name, font=FONT, fill=color)
        y += 24
    img.save("results/transforms_all.png")

    # Комбінована послідовність: S → R → T
    m_scale = S_matrix(SX, SY)
    m_rot = R(ANGLE)
    m_move = T(DX, DY)
    combined = mat_mul(m_move, mat_mul(m_rot, m_scale))

    p1 = apply(m_scale, BASE)
    p2 = apply(m_rot, p1)
    p3 = apply(m_move, p2)

    img, d = canvas()
    poly(d, BASE, (96, 165, 250), 3)
    poly(d, p1, (34, 197, 94), 3)
    poly(d, p2, (251, 146, 60), 3)
    poly(d, p3, (244, 114, 182), 3)
    legend = [("початкова", (96, 165, 250)), ("після масштабування", (34, 197, 94)),
              ("після обертання", (251, 146, 60)), ("після перенесення", (244, 114, 182))]
    y = 30
    for name, color in legend:
        d.text((20, y), name, font=FONT, fill=color)
        y += 24
    img.save("results/combined.png")

    def fmt(pts):
        return [(round(x, 2), round(y, 2)) for x, y in pts]

    print("Початкові:", BASE)
    print("Матриця S→R→T:", [[round(v, 4) for v in row] for row in combined])
    print("Після масштабування:", fmt(p1))
    print("Після обертання:   ", fmt(p2))
    print("Після перенесення: ", fmt(p3))
    print("saved results/transforms_all.png, results/combined.png")


if __name__ == "__main__":
    main()
