#!/usr/bin/env python3
"""Draw Hamilton's cigar soliton as _includes/cigar.svg.

    python3 scripts/make_cigar.py            write the include
    python3 scripts/make_cigar.py --check    verify the geometry and that the
                                             committed include is up to date

Only the Python standard library is needed, and only to redraw the figure: the
site build reads the committed include and never runs this script.

The surface is (R^2, ds^2 + tanh^2(s) dtheta^2) with potential
f(s) = -2 log cosh s, a steady gradient Ricci soliton of scalar curvature
4 sech^2(s). It is drawn through its isometric embedding as a surface of
revolution with profile (rho, z), seen slightly from the left:

    X = 0.96 z(s) + 0.28 rho(s) sin(theta),    Y = -rho(s) cos(theta).

One unit of the asymptotic radius is R = 100 drawing units. The circles are the
level sets f = -1.6 j, j = 1..10. The include receives `ring`, the index of the
highlighted level set, so the surface is the same on every page.
"""
import math
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "_includes" / "cigar.svg"
R = 100.0
COS, SIN = 0.96, 0.28
RINGS = 10
LENGTH = 16.0          # tip to the faded end, in radii: u = X / (R * LENGTH)
TAIL = 24.0            # the last 6% of ink dies out between LENGTH and TAIL
KNOTS = [0, .15, .3, .5, .7, .9, 1.15, 1.4, 1.7, 2.1, 2.6, 3.3, 4.5, 6.5]

# Outlines of the glyphs Sigma and italic c of Latin Modern Math (1000 units
# per em), so that the label needs neither a web font nor a math library.
SIGMA = "M665 236H640C622 69 554 42 397 42H121L372 326C381 336 381 342 381 342C381 347 377 352 374 356L169 652H400C569 652 619 616 640 458H665L637 683H82C58 683 56 683 56 660L305 298L67 27C57 16 57 14 57 11C57 0 67 0 82 0H637Z"
SUB_C = "M430 107C430 113 424 120 418 120C413 120 411 118 405 110C326 11 217 11 205 11C142 11 115 60 115 120C115 161 135 258 169 320C200 377 255 420 310 420C344 420 382 407 396 380C380 380 366 380 352 366C336 351 334 334 334 327C334 303 352 292 371 292C400 292 427 316 427 356C427 405 380 442 309 442C174 442 41 299 41 158C41 68 99 -11 203 -11C346 -11 430 95 430 107Z"


def sech(s):
    return 1 / math.cosh(s)


def rho(s):
    return math.tanh(s)


def z(s):
    q = math.sqrt(1 + sech(s) ** 2)
    return (math.sqrt(2) - q + math.log(1 + q) + math.log(math.cosh(s))
            - math.log(1 + math.sqrt(2)))


def d_rho(s):
    return sech(s) ** 2


def d_z(s):
    return math.sqrt(max(0.0, 1 - sech(s) ** 4))


def level(j):
    """s_j with f(s_j) = -1.6 j."""
    return math.acosh(math.exp(0.8 * j))


def fade(u):
    return 1 - 0.94 * max(0.0, (u - 0.28) / 0.72) ** 0.7


def point(s, th):
    return (R * (COS * z(s) + SIN * rho(s) * math.sin(th)),
            -R * rho(s) * math.cos(th))


def velocity(s, th):
    return (R * (COS * d_z(s) + SIN * d_rho(s) * math.sin(th)),
            -R * d_rho(s) * math.cos(th))


def bezier(a, b, th):
    """Cubic with the exact end points and tangents of the meridian."""
    h = (b - a) / 3
    (x0, y0), (x3, y3) = point(a, th), point(b, th)
    (u0, v0), (u3, v3) = velocity(a, th), velocity(b, th)
    return (x0, y0), (x0 + h * u0, y0 + h * v0), (x3 - h * u3, y3 - h * v3), (x3, y3)


def n(v):
    t = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


def meridian(deg):
    th = math.radians(deg)
    d = "M" + " ".join(map(n, point(0, th)))
    for a, b in zip(KNOTS, KNOTS[1:]):
        _, p1, p2, p3 = bezier(a, b, th)
        d += "C" + " ".join(n(c) for p in (p1, p2, p3) for c in p)
    return f'<path d="{d}H{n(R * TAIL)}"/>'


def ring(j):
    s = level(j)
    cx, b = R * COS * z(s), R * rho(s)
    a = SIN * b
    front = .08 + .62 * math.exp(-(j - 1) / 3)
    top, bottom = f"M{n(cx)} {n(-b)}", f"{n(cx)} {n(b)}"
    mark = "{% if include.ring == " + str(j) + " %}"
    return (
        f'<path class="cigar-back{mark} is-marked{{% endif %}}" '
        f'stroke-opacity="{mark}.4{{% else %}}{.35 * front:.3f}{{% endif %}}" '
        f'd="{top}A{n(a)} {n(b)} 0 0 1 {bottom}"/>',
        f'<path class="cigar-front{mark} is-marked{{% endif %}}" '
        f'stroke-opacity="{mark}.95{{% else %}}{front:.3f}{{% endif %}}" '
        f'd="{top}A{n(a)} {n(b)} 0 0 0 {bottom}"/>',
        (mark + '<g class="cigar-label" fill="currentColor" fill-opacity=".9" '
         f'transform="translate({n(cx)} {n(-b - 13)}) scale(.038 -.038)">'
         f'<path transform="translate(-530 0)" d="{SIGMA}"/>'
         f'<path transform="translate(205 -150) scale(.72)" d="{SUB_C}"/></g>{{% endif %}}'),
    )


def draw():
    stops = []
    us = [0, .28] + [.28 + .72 * (k / 12) ** 1.6 for k in range(1, 13)]
    for u in us:
        stops.append(f'<stop offset="{u * LENGTH / TAIL:.4f}" stop-color="currentColor" '
                     f'stop-opacity="{fade(u):.3f}"/>')
    stops.append('<stop offset="1" stop-color="currentColor" stop-opacity="0"/>')
    rings = [ring(j) for j in range(1, RINGS + 1)]
    fid = "{{ include.id | default: 'cigar' }}-fade"
    return "\n".join([
        "{%- comment -%} Generated by scripts/make_cigar.py; edit that file, not this one."
        " Parameters: ring (1 to 10), label (true to print Sigma_c), id. {%- endcomment -%}",
        f'<svg class="cigar" viewBox="-10 -160 {n(R * TAIL)} 270" fill="none" stroke="none" '
        'aria-hidden="true" focusable="false">',
        f'<defs><linearGradient id="{fid}" gradientUnits="userSpaceOnUse" x1="0" y1="0" '
        f'x2="{n(R * TAIL)}" y2="0">' + "".join(stops) + "</linearGradient></defs>",
        f'<g class="cigar-rear" stroke="url(#{fid})" stroke-opacity=".13">'
        + "".join(meridian(d) for d in (30, 60, 90, 120, 150)) + "</g>",
        '<g stroke="currentColor">' + "".join(r[0] for r in rings) + "</g>",
        f'<g class="cigar-near" stroke="url(#{fid})" stroke-opacity=".34">'
        + "".join(meridian(d) for d in (210, 240, 270, 300, 330)) + "</g>",
        f'<g class="cigar-outline" stroke="url(#{fid})" stroke-opacity=".6">'
        + meridian(0) + meridian(180) + "</g>",
        '<g stroke="currentColor">' + "".join(r[1] for r in rings) + "</g>",
        "{% if include.label %}" + "".join(r[2] for r in rings) + "{% endif %}",
        "</svg>", ""])


def check():
    def near(name, got, want, tol):
        assert abs(got - want) <= tol, f"{name}: {got} != {want}"
        print(f"ok  {name} = {got:.6f} (tolerance {tol})")

    near("rho(0)", rho(0), 0, 1e-12)
    near("z(0)", z(0), 0, 1e-12)
    h = 1e-5
    worst = speed = 0
    for k in range(1, 400):
        s = k / 50
        dr, dz = (rho(s + h) - rho(s - h)) / (2 * h), (z(s + h) - z(s - h)) / (2 * h)
        speed = max(speed, abs(dr * dr + dz * dz - 1))
        worst = max(worst, abs(dr - d_rho(s)), abs(dz - d_z(s)))
    near("max |rho'^2 + z'^2 - 1|, finite differences", speed, 0, 1e-8)
    near("max error of the analytic derivatives", worst, 0, 1e-8)
    for j, want in zip((2, 3, 4, 5), (1.74321, 2.51897, 3.28855, 4.05687)):
        near(f"centre of ring {j} / r", COS * z(level(j)), want, 5e-6)
        near(f"f(s_{j})", -2 * math.log(math.cosh(level(j))), -1.6 * j, 1e-9)
    # Distance from dense points of each Bezier piece to the true meridian.
    off = 0
    for deg in range(0, 360, 30):
        th = math.radians(deg)
        for a, b in zip(KNOTS, KNOTS[1:]):
            p = bezier(a, b, th)
            true = [point(a + (b - a) * i / 400, th) for i in range(401)]
            for i in range(1, 20):
                t = i / 20
                w = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
                x = sum(c * q[0] for c, q in zip(w, p))
                y = sum(c * q[1] for c, q in zip(w, p))
                off = max(off, min(math.hypot(x - u, y - v) for u, v in true))
    near("meridian error in units of r/100", off, 0, 0.25)
    assert OUT.read_text(encoding="utf-8") == draw(), "cigar.svg is stale: run make_cigar.py"
    print("ok  _includes/cigar.svg matches the generator")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        OUT.write_text(draw(), encoding="utf-8")
        print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
