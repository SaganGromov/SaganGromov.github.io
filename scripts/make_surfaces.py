#!/usr/bin/env python3
"""Draw the solitons of the banner as _includes/surfaces/*.svg.

    python3 scripts/make_surfaces.py            write the includes
    python3 scripts/make_surfaces.py --check    verify the geometry and that the
                                                committed includes are up to date

Only the Python standard library is needed, and only to redraw the figures: the
site build reads the committed includes and never runs this script.

All satisfy Ric + Hess f = lambda g, with lambda constant except on the sphere.

  cigar       Hamilton's cigar on R^2 (steady): ds^2 + tanh^2(s) dtheta^2 with
              f = -2 log cosh s. Isometric surface of revolution.
  bryant      Bryant soliton on R^4 (steady): dt^2 + a(t)^2 g_{S^3}, f''(0) = -1.
              A totally geodesic plane through the origin, isometric.
  koiso-cao   Koiso-Cao soliton on CP^2 # (-CP^2) (shrinking, Kaehler):
              dx^2/(4 phi) + phi s1^2 + x (s2^2 + s3^2), 1 <= x <= 3, f = mu x,
              lambda = 2. A totally geodesic holomorphic sphere, isometric.
  fik         Feldman-Ilmanen-Knopf soliton on C^2 blown up at the origin (shrinking,
              Kaehler): the metric of the Koiso-Cao soliton with 1 <= x < infinity,
              f = sqrt(2) x, lambda = 2 and phi = (x - 1)(x + sqrt(2) - 1)/(sqrt(2) x).
              A fibre of the line bundle over CP^1, isometric; it is asymptotic to
              a cone of half-angle 45 degrees.
  cylinder    Round cylinder S^2 x R (shrinking): f = lambda t^2 / 2. A great circle
              times the line, isometric.
  gaussian    Gaussian soliton on R^n (shrinking): f = lambda |x|^2 / 2. A plane.
  sphere      Round sphere with f the height, a gradient almost Ricci soliton:
              Hess f = -f g, hence lambda = n - 1 - f on the unit n-sphere.
  ivey        Ivey soliton on R^3 x S^3 (steady): dt^2 + a^2 g_{S^2} + b^2 g_{S^3},
              b(0) = 1, f''(0) = -4. Each level set S^2 x S^3 is drawn as a torus
              whose radii are in the ratio a/b, cut open. A schematic picture,
              not an embedding.

A surface of revolution with profile (w, z) is seen slightly from the left:

    X = 0.96 z(s) + 0.28 w(s) sin(theta),    Y = -w(s) cos(theta),

and the ones that open too fast for that (fik) or read better upright (sphere,
gaussian) are seen from above, with the axis vertical.

Level sets are taken at equal steps of f. Each include receives `ring`, the index
of the highlighted level set, so a surface is the same on every page. 100 drawing
units are the length --r of the style sheet.
"""
import math
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "_includes" / "surfaces"
COS, SIN = 0.96, 0.28
MARKS = range(1, 6)    # the level sets a page may highlight
TOP, HEIGHT = -175, 335
LENGTH = 1600.0        # an open surface fades from the tip to here;
OPEN = ("cigar", "bryant")
TAIL = 2400.0          # the last 6% of ink dies out between LENGTH and TAIL

# Outlines of the glyphs Sigma and italic c of Latin Modern Math (1000 units
# per em), so that the label needs neither a web font nor a math library.
SIGMA = "M665 236H640C622 69 554 42 397 42H121L372 326C381 336 381 342 381 342C381 347 377 352 374 356L169 652H400C569 652 619 616 640 458H665L637 683H82C58 683 56 683 56 660L305 298L67 27C57 16 57 14 57 11C57 0 67 0 82 0H637Z"
SUB_C = "M430 107C430 113 424 120 418 120C413 120 411 118 405 110C326 11 217 11 205 11C142 11 115 60 115 120C115 161 135 258 169 320C200 377 255 420 310 420C344 420 382 407 396 380C380 380 366 380 352 366C336 351 334 334 334 327C334 303 352 292 371 292C400 292 427 316 427 356C427 405 380 442 309 442C174 442 41 299 41 158C41 68 99 -11 203 -11C346 -11 430 95 430 107Z"


# ------------------------------------------------------------------ geometry

def sech(s):
    return 1 / math.cosh(s)


def simpson(fn, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (fn(a) + fn(b) + 4 * sum(fn(a + i * h) for i in range(1, n, 2))
                    + 2 * sum(fn(a + i * h) for i in range(2, n, 2)))


class Cigar:
    """Profiles return (s, w, z, w', z') with s the arc length."""

    @staticmethod
    def at(s):
        q = math.sqrt(1 + sech(s) ** 2)
        z = (math.sqrt(2) - q + math.log(1 + q) + math.log(math.cosh(s))
             - math.log(1 + math.sqrt(2)))
        return s, math.tanh(s), z, sech(s) ** 2, math.sqrt(max(0.0, 1 - sech(s) ** 4))

    @staticmethod
    def level(j):
        """s_j with f(s_j) = -1.6 j."""
        return math.acosh(math.exp(0.8 * j))


class Steady:
    """dt^2 + a^2 g_{S^p} + b^2 g_{S^q} with Ric + Hess f = 0, where S^p collapses
    at t = 0: Runge-Kutta from the power series at t = 0. Rows of the table are
    (a, a', b, b', f', f, z), z being the height of the revolution surface."""

    def __init__(self, p, q, fpp, t1, n):
        self.p, self.q = p, q
        b2 = (q - 1) / (2 * (p + 1)) if q else 0.0
        a3 = (fpp - 2 * q * b2) / (6 * p)
        t, self.t0 = 1e-3, .1
        y = [t + a3 * t ** 3, 1 + 3 * a3 * t * t, 1 + b2 * t * t, 2 * b2 * t, fpp * t,
             fpp / 2 * t * t, math.sqrt(-6 * a3) * t * t / 2 if a3 < 0 else 0.0]
        # Small steps while 1/a is large, then the table.
        for _ in range(2000):
            y = self.step(y, (self.t0 - t) / 2000)
        self.h = (t1 - self.t0) / n
        self.rows = [y]
        for _ in range(n):
            y = self.step(y, self.h)
            self.rows.append(y)

    def step(self, y, h):
        k1 = self.rhs(y)
        k2 = self.rhs([u + h / 2 * k for u, k in zip(y, k1)])
        k3 = self.rhs([u + h / 2 * k for u, k in zip(y, k2)])
        k4 = self.rhs([u + h * k for u, k in zip(y, k3)])
        return [u + h / 6 * (a + 2 * b + 2 * c + d)
                for u, a, b, c, d in zip(y, k1, k2, k3, k4)]

    def rhs(self, y):
        p, q = self.p, self.q
        a, da, b, db, df = y[:5]
        dda = (p - 1) * (1 - da * da) / a + df * da - q * da * db / b
        ddb = (q - 1) * (1 - db * db) / b - p * da * db / a + df * db if q else 0.0
        return [da, dda, db, ddb, p * dda / a + q * ddb / b, df,
                math.sqrt(max(0.0, 1 - da * da))]

    def scalar(self, y):
        """Scalar curvature, from the metric alone."""
        p, q = self.p, self.q
        a, da, b, db = y[:4]
        _, dda, _, ddb = self.rhs(y)[:4]
        return (-2 * p * dda / a - 2 * q * ddb / b + p * (p - 1) * (1 - da * da) / a ** 2
                + q * (q - 1) * (1 - db * db) / b ** 2 - 2 * p * q * da * db / (a * b))

    def row(self, t):
        """Cubic Hermite interpolation of the table."""
        i = min(max(int((t - self.t0) / self.h), 0), len(self.rows) - 2)
        u = (t - self.t0) / self.h - i
        y0, y1 = self.rows[i], self.rows[i + 1]
        return [(1 + 2 * u) * (1 - u) ** 2 * a + u * (1 - u) ** 2 * self.h * da
                + u * u * (3 - 2 * u) * b + u * u * (u - 1) * self.h * db
                for a, b, da, db in zip(y0, y1, self.rhs(y0), self.rhs(y1))]

    def time(self, column, value):
        """t at which a monotone column of the table takes a value."""
        lo, hi = self.t0, self.t0 + self.h * (len(self.rows) - 1)
        sign = 1 if self.row(hi)[column] > self.row(lo)[column] else -1
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if sign * (self.row(mid)[column] - value) < 0 else (lo, mid)
        return (lo + hi) / 2

    def at(self, t):
        if t == 0:
            return 0, 0, 0, 1, 0
        y = self.row(t)
        return t, y[0], y[6], y[1], math.sqrt(max(0.0, 1 - y[1] ** 2))


class KoisoCao:
    """Momentum profile: phi' + (1/x - mu) phi = 2 - x, phi(1) = phi(3) = 0.
    The fibre is dx^2/(4 phi) + phi dpsi^2; it is parametrized by u in [0, 1],
    x = 2 - cos(pi u), which is smooth at both poles."""

    def __init__(self):
        # mu is fixed by phi(3) = 0.
        lo, hi = 0.1, 3.0
        for _ in range(100):
            self.mu = (lo + hi) / 2
            lo, hi = (self.mu, hi) if self.integral(3) < 0 else (lo, self.mu)

    def integral(self, x):
        """Integral of (2 - y) y exp(-mu y) over [1, x], in closed form."""
        m = self.mu
        a = 1 / m
        b = (2 * a - 2) / m
        c = b / m
        return (math.exp(-m * x) * (a * x * x + b * x + c) - math.exp(-m) * (a + b + c))

    def phi(self, x):
        return max(0.0, math.exp(self.mu * x) / x * self.integral(x))

    def d_phi(self, x):
        return 2 - x - (1 / x - self.mu) * self.phi(x)

    def speed(self, u):
        """ds/du."""
        s = math.sin(math.pi * u)
        if s < 1e-4:
            return math.pi / math.sqrt(2)
        return math.pi * s / (2 * math.sqrt(self.phi(2 - math.cos(math.pi * u))))

    def slope(self, u):
        """dz/ds, since dw/ds = phi'."""
        return math.sqrt(max(0.0, 1 - self.d_phi(2 - math.cos(math.pi * u)) ** 2))

    def at(self, u):
        x = 2 - math.cos(math.pi * u)
        return (simpson(self.speed, 0, u), math.sqrt(self.phi(x)),
                simpson(lambda v: self.speed(v) * self.slope(v), 0, u),
                self.d_phi(x), self.slope(u))

    @staticmethod
    def level(j):
        """Ten level sets at equal steps of x, hence of f = mu x."""
        return math.acos(2 - (1 + 2 * j / 11)) / math.pi


class FIK:
    """The equation of KoisoCao on [1, infinity). Its solutions grow exponentially
    unless the integral of (2 - y) y exp(-mu y) over [1, infinity) vanishes, which
    reads mu^2 = 2. Parametrized by v = sqrt(x - 1), smooth at the tip."""
    mu = math.sqrt(2)

    @classmethod
    def phi(cls, x):
        return (x - 1) * (x + cls.mu - 1) / (cls.mu * x)

    @classmethod
    def d_phi(cls, x):
        return (1 + (cls.mu - 1) / x ** 2) / cls.mu

    @classmethod
    def speed(cls, v):
        """ds/dv = (dx/dv) / (2 sqrt(phi))."""
        x = 1 + v * v
        return math.sqrt(cls.mu * x / (x + cls.mu - 1))

    @classmethod
    def at(cls, v):
        x = 1 + v * v
        slope = lambda u: math.sqrt(max(0.0, 1 - cls.d_phi(1 + u * u) ** 2))
        return (simpson(cls.speed, 0, v), math.sqrt(cls.phi(x)),
                simpson(lambda u: cls.speed(u) * slope(u), 0, v), cls.d_phi(x), slope(v))


# ------------------------------------------------------------------- drawing

def n(v):
    t = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


def fade(u):
    return 1 - 0.94 * max(0.0, (u - 0.28) / 0.72) ** 0.7


def when(j, yes, no=""):
    return ("{% if include.ring == " + str(j) + " %}" + yes
            + ("{% else %}" + no if no else "") + "{% endif %}")


def label(x, y):
    return ('<g class="s-label" fill="currentColor" fill-opacity=".9" '
            f'transform="translate({n(x)} {n(y - 13)}) scale(.038 -.038)">'
            f'<path transform="translate(-530 0)" d="{SIGMA}"/>'
            f'<path transform="translate(205 -150) scale(.72)" d="{SUB_C}"/></g>')


def svg(name, box, body):
    shape = "is-open" if name in OPEN else "is-closed"
    return "\n".join([
        "{%- comment -%} Generated by scripts/make_surfaces.py; edit that file, not this"
        " one. Parameters: ring (1 to 5), label (true to print Sigma_c), id."
        " {%- endcomment -%}",
        f'<svg class="surface surface-{name} {shape}" viewBox="{box}" fill="none" '
        'stroke="none" aria-hidden="true" focusable="false">', *body, "</svg>", ""])


def meridian(profile, knots, scale, deg):
    """Cubics with the exact end points and tangents of the meridian."""
    c = math.cos(math.radians(deg))
    e = math.sin(math.radians(deg))
    pts = []
    for k in knots:
        s, w, z, dw, dz = profile.at(k)
        pts.append((s, scale * (COS * z + SIN * w * e), -scale * w * c,
                    scale * (COS * dz + SIN * dw * e), -scale * dw * c))
    d = f"M{n(pts[0][1])} {n(pts[0][2])}"
    for (s0, x0, y0, u0, v0), (s1, x1, y1, u1, v1) in zip(pts, pts[1:]):
        h = (s1 - s0) / 3
        d += "C" + " ".join(map(n, (x0 + h * u0, y0 + h * v0, x1 - h * u1, y1 - h * v1,
                                    x1, y1)))
    return d


def revolution(name, profile, knots, scale, levels, shift=0.0):
    """levels: (parameter, opacity) of each circle."""
    is_open = name in OPEN
    tail = f"H{n(TAIL)}" if name == "cigar" else ""
    lines = {d: f'<path d="{meridian(profile, knots, scale, d)}{tail}"/>'
             for d in range(0, 360, 30)}
    defs, paint = [], "currentColor"
    if is_open:
        fid = "{{ include.id | default: 'banner' }}-" + name
        us = [0, .28] + [.28 + .72 * (k / 12) ** 1.6 for k in range(1, 13)]
        defs = [f'<defs><linearGradient id="{fid}" gradientUnits="userSpaceOnUse" x1="0" '
                f'y1="0" x2="{n(TAIL)}" y2="0">'
                + "".join(f'<stop offset="{u * LENGTH / TAIL:.4f}" stop-color="currentColor" '
                          f'stop-opacity="{fade(u):.3f}"/>' for u in us)
                + '<stop offset="1" stop-color="currentColor" stop-opacity="0"/>'
                "</linearGradient></defs>"]
        paint = f"url(#{fid})"
    back, front, labels = "", "", ""
    for j, (at, op) in enumerate(levels, start=1):
        _, w, z, _, _ = profile.at(at)
        cx, b = scale * COS * z, scale * w
        for kind, sweep, strong, weak in (("back", 1, ".4", .35 * op),
                                          ("front", 0, ".95", op)):
            marked = j in MARKS
            p = (f'<path class="s-{kind}{when(j, " is-marked") if marked else ""}" '
                 f'stroke-opacity="{when(j, strong, f"{weak:.3f}") if marked else f"{weak:.3f}"}" '
                 f'd="M{n(cx)} {n(-b)}A{n(SIN * b)} {n(b)} 0 0 {sweep} {n(cx)} {n(b)}"/>')
            if kind == "back":
                back += p
            else:
                front += p
        if j in MARKS:
            labels += when(j, label(cx, -b))
    box = (f"-10 {TOP} {n(TAIL)} {HEIGHT}" if is_open
           else f"{n(shift - 250)} {TOP} 500 {HEIGHT}")
    return svg(name, box, defs + [
        f'<g class="s-rear" stroke="{paint}" stroke-opacity=".13">'
        + "".join(lines[d] for d in (30, 60, 90, 120, 150)) + "</g>",
        f'<g stroke="currentColor">{back}</g>',
        f'<g class="s-near" stroke="{paint}" stroke-opacity=".34">'
        + "".join(lines[d] for d in (210, 240, 270, 300, 330)) + "</g>",
        f'<g class="s-outline" stroke="{paint}" stroke-opacity=".6">'
        + lines[0] + lines[180] + "</g>",
        f'<g stroke="currentColor">{front}</g>',
        "{% if include.label %}" + labels + "{% endif %}"])


def upright(name, profile, knots, scale, levels, base, up, tilt, defs=(), paint="currentColor",
            rim="", fades=None, shift=(24, 0)):
    """A surface of revolution seen from above, with a vertical axis: `up` is 1 if
    the profile starts at the bottom, -1 if it starts at the top, `base` the height
    of that point on the page and `tilt` the sine of the elevation of the view.
    `fades` gives an opacity to each piece of the meridians between two knots."""
    cos = math.sqrt(1 - tilt * tilt)
    flat = not any(profile.at(k)[2] for k in knots)

    def line(deg):
        c, e = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        pts = []
        for k in knots:
            s, w, z, dw, dz = profile.at(k)
            pts.append((s, scale * w * c, base + scale * (tilt * w * e - up * cos * z),
                        scale * dw * c, scale * (tilt * dw * e - up * cos * dz)))
        return [(f"M{n(x0)} {n(y0)}", "C" + " ".join(map(n, (
            x0 + (s1 - s0) / 3 * u0, y0 + (s1 - s0) / 3 * v0,
            x1 - (s1 - s0) / 3 * u1, y1 - (s1 - s0) / 3 * v1, x1, y1))))
                for (s0, x0, y0, u0, v0), (s1, x1, y1, u1, v1) in zip(pts, pts[1:])]

    def group(kind, degs, op):
        lines = [line(d) for d in degs]
        if fades:
            body = "".join(f'<path stroke-opacity="{op * f:.3f}" d="'
                           + "".join(m + c for m, c in pieces) + '"/>'
                           for f, pieces in zip(fades, zip(*lines)))
        else:
            body = "".join(f'<path d="{p[0][0]}{"".join(c for _, c in p)}"/>' for p in lines)
        return (f'<g class="s-{kind}" stroke="{paint}" stroke-opacity="{op}">'
                f"{rim if kind == 'outline' and rim else body}</g>")

    back, front, labels = "", "", ""
    for j, (at, op) in enumerate(levels, start=1):
        _, w, z, _, _ = profile.at(at)
        a, y = scale * w, base - up * scale * cos * z
        for kind, sweep, strong, weak in (("back", 1, ".95" if flat else ".4",
                                           op if flat else .35 * op), ("front", 0, ".95", op)):
            marked = j in MARKS
            solid = "front" if flat else kind
            p = (f'<path class="s-{solid}{when(j, " is-marked") if marked else ""}" '
                 f'stroke-opacity="{when(j, strong, f"{weak:.3f}") if marked else f"{weak:.3f}"}" '
                 f'd="M{n(-a)} {n(y)}A{n(a)} {n(tilt * a)} 0 0 {sweep} {n(a)} {n(y)}"/>')
            if kind == "back":
                back += p
            else:
                front += p
        if j in MARKS:
            labels += when(j, label(a + shift[0], y + shift[1]))
    return svg(name, f"-250 {TOP} 500 {HEIGHT}", list(defs) + [
        group("rear", (210, 240, 270, 300, 330), .34 if flat else .13),
        f'<g stroke="currentColor">{back}</g>',
        group("near", (30, 60, 90, 120, 150), .34),
        group("outline", (0, 180), .6),
        f'<g stroke="currentColor">{front}</g>',
        "{% if include.label %}" + labels + "{% endif %}"])


CIGAR_KNOTS = [0, .15, .3, .5, .7, .9, 1.15, 1.4, 1.7, 2.1, 2.6, 3.3, 4.5, 6.5]


def draw_cigar():
    levels = [(Cigar.level(j), .08 + .62 * math.exp(-(j - 1) / 3)) for j in range(1, 11)]
    return revolution("cigar", Cigar, CIGAR_KNOTS, 100.0, levels)


def by_curvature(rs, top, low=.08, span=.62):
    return [low + span * (r - rs[-1]) / (top - rs[-1]) for r in rs]


def bryant():
    s = Steady(3, 0, -1.0, 420, 42000)
    # Scale: radius 128 at distance 1300, where the number stands on a wide screen.
    scale = 1.0
    for _ in range(60):
        scale *= (128 / (scale * s.row(s.time(6, 1300 / COS / scale))[0])) ** .5
    step = s.row(s.time(6, 800 / COS / scale))[5] / 10
    ts = [s.time(5, j * step) for j in range(1, 11)]
    ops = by_curvature([s.scalar(s.row(t)) for t in ts], s.scalar(s.rows[0]), .14, .56)
    end = s.time(6, TAIL / COS / scale)
    knots = [0] + [end * (k / 16) ** 2.6 for k in range(1, 17)]
    return s, knots, scale, list(zip(ts, ops))


def draw_bryant():
    return revolution("bryant", *bryant())


def draw_koiso_cao():
    k = KoisoCao()
    widest = max(math.sqrt(k.phi(1 + i / 1000)) for i in range(2001))
    scale = 122 / widest
    curvature = [8 - 4 * k.mu * (2 - x + k.mu * k.phi(x)) for x in
                 (1 + i / 500 for i in range(1001))]
    lo, hi = min(curvature), max(curvature)
    levels = []
    for j in range(1, 11):
        x = 1 + 2 * j / 11
        r = 8 - 4 * k.mu * (2 - x + k.mu * k.phi(x))
        levels.append((k.level(j), .15 + .5 * (r - lo) / (hi - lo)))
    return revolution("koiso-cao", k, [i / 12 for i in range(13)], scale, levels,
                      shift=scale * COS * k.at(1)[2] / 2)


def fik():
    """The fibre up to x = 1 + 11 q, with ten level sets at equal steps q of x."""
    top = 225.0                      # radius of the last circle on the page
    q = 1.15
    end = math.sqrt(11 * q)
    scale = top / FIK.at(end)[1]
    levels = []
    for j in range(1, 11):
        x = 1 + j * q
        r = 8 - 4 * FIK.mu * (2 - x + FIK.mu * FIK.phi(x))
        levels.append((math.sqrt(j * q), r))
    r0 = 8 - 4 * FIK.mu
    ops = by_curvature([r for _, r in levels], r0, .16, .54)
    return [end * i / 8 for i in range(9)], scale, [(v, o) for (v, _), o in zip(levels, ops)]


def draw_fik():
    knots, scale, levels = fik()
    return upright("fik", FIK, knots, scale, levels, 128.0, 1, SIN,
                   fades=[1, 1, .95, .85, .7, .5, .3, .12], shift=(36, 34))


class Plane:
    at = staticmethod(lambda s: (s, s, 0.0, 1.0, 0.0))


def draw_gaussian():
    """Circles at equal steps of |x|^2, seen from an elevation of 30 degrees."""
    levels = [(math.sqrt(j / 11), .62 * fade(math.sqrt(j / 11))) for j in range(1, 11)]
    fid = "{{ include.id | default: 'banner' }}-gaussian"
    defs = [f'<defs><radialGradient id="{fid}" gradientUnits="userSpaceOnUse" cx="0" cy="0" '
            'r="240" gradientTransform="scale(1 .5)">'
            + "".join(f'<stop offset="{u}" stop-color="currentColor" stop-opacity="{o}"/>'
                      for u, o in ((0, 1), (.5, .9), (.8, .5), (1, 0)))
            + "</radialGradient></defs>"]
    return upright("gaussian", Plane, [0, 1], 240.0, levels, 0.0, 1, .5, defs, f"url(#{fid})")


class Sphere:
    at = staticmethod(lambda s: (s, math.sin(s), 1 - math.cos(s), math.cos(s), math.sin(s)))


def draw_sphere():
    """Parallels at equal steps of the height; the outline is the true contour."""
    r = 122.0
    levels = [(math.acos(1 - 2 * j / 11), .42) for j in range(1, 11)]
    return upright("sphere", Sphere, [math.pi * i / 8 for i in range(9)], r, levels,
                   -r * COS, -1, SIN, rim=f'<circle r="{n(r)}"/>')


def draw_cylinder():
    """Level sets are pairs of circles at t = +-sqrt(j) times a step."""
    r, end = 100.0, 215.0
    fid = "{{ include.id | default: 'banner' }}-cylinder"
    defs = [f'<defs><linearGradient id="{fid}" gradientUnits="userSpaceOnUse" '
            f'x1="{n(-end)}" y1="0" x2="{n(end)}" y2="0">'
            + "".join(f'<stop offset="{u}" stop-color="currentColor" stop-opacity="{o}"/>'
                      for u, o in ((0, 0), (.2, .6), (.35, 1), (.65, 1), (.8, .6), (1, 0)))
            + "</linearGradient></defs>"]

    def line(deg):
        th = math.radians(deg)
        x, y = SIN * r * math.sin(th), -r * math.cos(th)
        # A path that is exactly horizontal has an empty box, which a gradient in
        # user space does not mind.
        return f'<path d="M{n(x - end)} {n(y)}H{n(x + end)}"/>'

    def arc(x, sweep):
        return f"M{n(x)} {n(-r)}A{n(SIN * r)} {n(r)} 0 0 {sweep} {n(x)} {n(r)}"

    back, front, labels = "", "", ""
    # The circle t = 0, where f attains its minimum.
    soul = (f'<path stroke-opacity=".25" d="{arc(0, 1)}"/>', f'<path stroke-opacity=".6" d="{arc(0, 0)}"/>')
    for j in range(1, 9):
        x = COS * 66 * math.sqrt(j)
        op = .55 * fade(x / end)
        for kind, sweep, strong, weak in (("back", 1, ".4", .35 * op), ("front", 0, ".95", op)):
            marked = j in MARKS
            p = (f'<path class="s-{kind}{when(j, " is-marked") if marked else ""}" '
                 f'stroke-opacity="{when(j, strong, f"{weak:.3f}") if marked else f"{weak:.3f}"}" '
                 f'd="{arc(-x, sweep)}{arc(x, sweep)}"/>')
            if kind == "back":
                back += p
            else:
                front += p
        if j in MARKS:
            labels += when(j, label(x, -r))
    group = lambda degs: "".join(line(d) for d in degs)
    return svg("cylinder", f"-250 {TOP} 500 {HEIGHT}", defs + [
        f'<g class="s-rear" stroke="url(#{fid})" stroke-opacity=".13">'
        + group((30, 60, 90, 120, 150)) + "</g>",
        f'<g stroke="currentColor">{soul[0]}{back}</g>',
        f'<g class="s-near" stroke="url(#{fid})" stroke-opacity=".34">'
        + group((210, 240, 270, 300, 330)) + "</g>",
        f'<g class="s-outline" stroke="url(#{fid})" stroke-opacity=".6">' + group((0, 180)) + "</g>",
        f'<g stroke="currentColor">{soul[1]}{front}</g>',
        "{% if include.label %}" + labels + "{% endif %}"])


# The Ivey tori: core radius, elevation of the view, half-width of the removed
# wedge, and the two cut faces. The wedge faces the reader.
CORE = 132.0
ELEV = math.radians(22)
CUT = math.radians(42)
FACES = (-math.pi / 2 + CUT, 3 * math.pi / 2 - CUT)


def torus(th, ph, r):
    rho = CORE + r * math.cos(ph)
    return (rho * math.cos(th),
            -(r * math.sin(ph) * math.cos(ELEV) + rho * math.sin(th) * math.sin(ELEV)))


def facing(th, ph):
    return (-math.cos(ph) * math.sin(th) * math.cos(ELEV) + math.sin(ph) * math.sin(ELEV)) > 0


def curve(fn, a, b, piece=math.pi / 4):
    """A smooth curve as cubics, with tangents by central differences."""
    k = max(1, math.ceil(abs(b - a) / piece - 1e-9))
    h, e = (b - a) / k, 1e-5
    d = "M" + " ".join(map(n, fn(a)))
    for i in range(k):
        t0, t1 = a + i * h, a + (i + 1) * h
        (x0, y0), (x1, y1) = fn(t0), fn(t1)
        u0, v0, u1, v1 = ((p - q) / (2 * e) * h / 3 for t in (t0, t1)
                          for p, q in zip(fn(t + e), fn(t - e)))
        d += "C" + " ".join(map(n, (x0 + u0, y0 + v0, x1 - u1, y1 - v1, x1, y1)))
    return d


def split(fn, seen, a, b):
    """The parts of a curve in front and behind, as two path strings."""
    cuts, m = [a], 720
    for i in range(m):
        lo, hi = a + (b - a) * i / m, a + (b - a) * (i + 1) / m
        if seen(lo) != seen(hi):
            side = seen(lo)
            for _ in range(40):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if seen(mid) == side else (lo, mid)
            cuts.append((lo + hi) / 2)
    cuts.append(b)
    parts = {True: "", False: ""}
    for lo, hi in zip(cuts, cuts[1:]):
        if hi - lo > 1e-6:
            parts[seen((lo + hi) / 2)] += curve(fn, lo, hi)
    return parts[True], parts[False]


def ivey():
    s = Steady(2, 3, -4.0, 30, 6000)
    ts = [s.time(5, -.12 * j) for j in range(1, 11)]
    radii = [CORE * s.row(t)[0] / s.row(t)[2] for t in ts]
    ops = by_curvature([s.scalar(s.row(t)) for t in ts], s.scalar(s.rows[0]))
    last = s.row(s.time(5, -.12 * 14))
    return s, ts, radii, ops, CORE * last[0] / last[2]


def draw_ivey():
    _, _, radii, ops, outer = ivey()

    def stroke(d, op, kind=""):
        return f'<path{kind} stroke-opacity="{op:.3f}" d="{d}"/>' if d else ""

    def pair(d, f_op, b_op):
        return stroke(d[1], b_op) + stroke(d[0], f_op)

    def longitude(r, ph):
        return split(lambda t: torus(t, ph, r), lambda t: facing(t, ph), *FACES)

    # The soul S^3 (t = 0) is the core circle; the spokes are gradient lines of f.
    soul = split(lambda t: torus(t, 0, 0), lambda t: math.sin(t) < 0, *FACES)
    body = ['<g class="s-outline" stroke="currentColor">' + pair(soul, .6, .25) + "</g>"]
    spokes = ""
    for a, b in ((0, .3), (.3, .5), (.5, .7), (.7, .85), (.85, 1)):
        d = "".join("M" + " ".join(map(n, torus(th, math.radians(30 * k + 15), a * outer)))
                    + "L" + " ".join(map(n, torus(th, math.radians(30 * k + 15), b * outer)))
                    for th in FACES for k in range(12))
        spokes += stroke(d, .35 * fade((a + b) / 2))
    body.append(f'<g class="s-near" stroke="currentColor">{spokes}</g>')
    rings = marks = labels = ""
    for j, (r, op) in enumerate(zip(radii, ops), start=1):
        section = "".join(curve(lambda p, t=th: torus(t, p, r), 0, 2 * math.pi) for th in FACES)
        # Circles of the S^3 factor: the crest, and the silhouette of the last torus.
        k = .7 if j == 10 else .35
        plain = stroke(section, op) + "".join(
            pair(longitude(r, math.radians(p)), k * op, .35 * k * op)
            for p in ((0, 90, 270) if j == 10 else (90,)))
        if j not in MARKS:
            rings += plain
            continue
        rings += "{% unless include.ring == " + str(j) + " %}" + plain + "{% endunless %}"
        # The highlighted level carries its net of S^3 circles and S^2 circles.
        lon = [longitude(r, math.radians(p)) for p in (0, 90, 180, 270)]
        step = (FACES[1] - FACES[0]) / 9
        mer = [split(lambda p, t=FACES[0] + i * step: torus(t, p, r),
                     lambda p, t=FACES[0] + i * step: facing(t, p), 0, 2 * math.pi)
               for i in range(1, 9)]
        net = (stroke("".join(d[1] for d in lon), .4) + stroke("".join(d[1] for d in mer), .3)
               + stroke("".join(d[0] for d in mer), .7) + stroke("".join(d[0] for d in lon), .95))
        marks += when(j, net + f'<path class="s-front is-marked" stroke-opacity=".95" d="{section}"/>')
        labels += when(j, label(*torus(math.pi / 2, math.pi / 2, r)))
    body += [f'<g stroke="currentColor">{rings}</g>',
             f'<g stroke="currentColor">{marks}</g>',
             "{% if include.label %}" + labels + "{% endif %}"]
    return svg("ivey", f"-250 {TOP} 500 {HEIGHT}", body)


DRAW = {"cigar": draw_cigar, "ivey": draw_ivey, "bryant": draw_bryant,
        "koiso-cao": draw_koiso_cao, "fik": draw_fik, "sphere": draw_sphere,
        "cylinder": draw_cylinder, "gaussian": draw_gaussian}


# -------------------------------------------------------------------- checks

def near(name, got, want, tol):
    assert abs(got - want) <= tol, f"{name}: {got} != {want}"
    print(f"ok  {name} = {got:.6g} (tolerance {tol})")


def check_meridians(name, profile, knots, scale):
    """Distance from the cubics to the true meridian, at the steepest angles."""
    off = 0
    for a, b in zip(knots, knots[1:]):
        (s0, w0, z0, dw0, dz0), (s1, w1, z1, dw1, dz1) = profile.at(a), profile.at(b)
        h = (s1 - s0) / 3
        true = [profile.at(a + (b - a) * i / 100)[1:3] for i in range(101)]
        for i in range(1, 10):
            t = i / 10
            c = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
            w = sum(x * y for x, y in zip(c, (w0, w0 + h * dw0, w1 - h * dw1, w1)))
            z = sum(x * y for x, y in zip(c, (z0, z0 + h * dz0, z1 - h * dz1, z1)))
            best = 1e9
            for (p, q), (u, v) in zip(true, true[1:]):
                du, dv = u - p, v - q
                m = min(1, max(0, ((w - p) * du + (z - q) * dv) / (du * du + dv * dv)))
                best = min(best, math.hypot(w - p - m * du, z - q - m * dv))
            off = max(off, scale * best)
    near(f"{name}: meridian error in units of r/100", off, 0, .3)


def check_steady(name, s, want):
    """R + |grad f|^2 is constant on a steady soliton, so it equals R at t = 0,
    which is -(p + 1) f''(0). The equations integrated do not impose it."""
    c = [s.scalar(y) + y[4] ** 2 for y in s.rows]
    near(f"{name}: max of |R + |grad f|^2 - {want}|", max(abs(v - want) for v in c), 0, 1e-4)


def kaehler_residual(k, lo, hi):
    """Ric + Hess f - 2g in the directions dt, s1, s2 for f = mu x and the metric
    dt^2 + A^2 s1^2 + B^2 (s2^2 + s3^2), with A = sqrt(phi) and B = sqrt(x)."""
    worst = 0
    for i in range(1, 100):
        x, e = lo + (hi - lo) * i / 100, 1e-4
        p, d = k.phi(x), k.d_phi(x)
        dd = (k.d_phi(x + e) - k.d_phi(x - e)) / (2 * e)
        xt, xtt = 2 * math.sqrt(p), 2 * d
        A, B = math.sqrt(p), math.sqrt(x)
        At, Bt = d / (2 * A) * xt, xt / (2 * B)
        Att = (dd / (2 * A) - d * d / (4 * A ** 3)) * xt ** 2 + d / (2 * A) * xtt
        Btt = -xt ** 2 / (4 * B ** 3) + xtt / (2 * B)
        ft, ftt = k.mu * xt, k.mu * xtt
        worst = max(worst, abs(-Att / A - 2 * Btt / B + ftt - 2),
                    abs(-Att / A - 2 * At * Bt / (A * B) + 2 * A ** 2 / B ** 4 + ft * At / A - 2),
                    abs(-Btt / B - Bt ** 2 / B ** 2 - At * Bt / (A * B) + 4 / B ** 2
                        - 2 * A ** 2 / B ** 4 + ft * Bt / B - 2))
    return worst


def check():
    near("cigar: rho(0)", Cigar.at(0)[1], 0, 1e-12)
    near("cigar: z(0)", Cigar.at(0)[2], 0, 1e-12)
    h = 1e-5
    speed = 0
    for k in range(1, 400):
        a, b = Cigar.at(k / 50 - h), Cigar.at(k / 50 + h)
        speed = max(speed, abs(((b[1] - a[1]) ** 2 + (b[2] - a[2]) ** 2) / (4 * h * h) - 1))
    near("cigar: max |rho'^2 + z'^2 - 1|, finite differences", speed, 0, 1e-8)
    for j, want in zip((2, 3, 4, 5), (1.74321, 2.51897, 3.28855, 4.05687)):
        near(f"cigar: centre of ring {j} / r", COS * Cigar.at(Cigar.level(j))[2], want, 5e-6)
    check_meridians("cigar", Cigar, CIGAR_KNOTS, 100)

    s, knots, scale, levels = bryant()
    check_steady("bryant", s, 4)
    a, b = s.row(100), s.row(400)
    near("bryant: growth exponent of a(t)", math.log(b[0] / a[0]) / math.log(4), .5, .01)
    check_meridians("bryant", s, knots, scale)

    s, ts, radii, _, _ = ivey()
    check_steady("ivey", s, 12)
    last = s.rows[-1]
    near("ivey: a/b far out, against 1/sqrt 2", last[0] / last[2], math.sqrt(.5), .01)
    assert radii == sorted(radii), "ivey: the tori are not nested"
    print("ok  ivey: the ten tori are nested")

    k = KoisoCao()
    near("koiso-cao: mu", k.mu, .527620, 1e-6)
    near("koiso-cao: phi'(1)", k.d_phi(1), 1, 1e-9)
    near("koiso-cao: phi'(3)", k.d_phi(3), -1, 1e-9)
    near("koiso-cao: max |Ric + Hess f - 2g|", kaehler_residual(k, 1, 3), 0, 1e-5)
    check_meridians("koiso-cao", k, [i / 12 for i in range(13)],
                    122 / max(math.sqrt(k.phi(1 + i / 100)) for i in range(201)))

    knots, scale, _ = fik()
    near("fik: phi(1)", FIK.phi(1), 0, 1e-12)
    near("fik: phi'(1), so the tip is smooth", FIK.d_phi(1), 1, 1e-12)
    near("fik: max |phi' + (1/x - mu) phi - (2 - x)|",
         max(abs(FIK.d_phi(x) + (1 / x - FIK.mu) * FIK.phi(x) - 2 + x)
             for x in (1 + i / 10 for i in range(300))), 0, 1e-9)
    near("fik: max |Ric + Hess f - 2g|", kaehler_residual(FIK, 1, 14), 0, 1e-5)
    near("fik: slope far out, against the cone of 45 degrees", FIK.at(200)[3] / FIK.at(200)[4], 1, 1e-4)
    check_meridians("fik", FIK, knots, scale)
    check_meridians("sphere", Sphere, [math.pi * i / 8 for i in range(9)], 122)

    for name, draw in DRAW.items():
        assert (OUT / f"{name}.svg").read_text(encoding="utf-8") == draw(), \
            f"{name}.svg is stale: run make_surfaces.py"
    print("ok  _includes/surfaces/ matches the generator")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        for name, draw in DRAW.items():
            path = OUT / f"{name}.svg"
            path.write_text(draw(), encoding="utf-8")
            print(f"wrote {path.name} ({path.stat().st_size} bytes)")
