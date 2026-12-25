"""Pen strokes to outlines. Each stroke becomes one closed contour with the same points at every weight, so the
weights of the variable font interpolate."""
import math
K = 0.5522847498

def parse(s):
    """A stroke as cubic segments, whether it closes, and drops as (x, y, r)."""
    t = s.split(); i = 0; at = start = None; seg = []; closed = False
    n = lambda k: [float(v) for v in t[i + 1:i + 1 + k]]
    line = lambda a, b: (a, (a[0] + (b[0] - a[0]) / 3, a[1] + (b[1] - a[1]) / 3), (a[0] + (b[0] - a[0]) * 2 / 3, a[1] + (b[1] - a[1]) * 2 / 3), b)
    while i < len(t):
        c = t[i]
        if c == "M": at = start = tuple(n(2)); i += 3
        elif c == "L": to = tuple(n(2)); seg.append(line(at, to)); at = to; i += 3
        elif c == "C": v = n(6); seg.append((at, (v[0], v[1]), (v[2], v[3]), (v[4], v[5]))); at = (v[4], v[5]); i += 7
        elif c == "Q":
            to = tuple(n(2)); dx, dy = to[0] - at[0], to[1] - at[1]
            seg.append((at, (at[0], at[1] + dy * K), (to[0] - dx * K, to[1]), to) if t[i + 3] == "v" else (at, (at[0] + dx * K, at[1]), (to[0], to[1] - dy * K), to)); at = to; i += 4
        elif c == "Z": closed = True; i += 1
    return seg, closed

def unit(a, b):
    d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; return ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
def split(s):
    m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    a, b, c, d = s; ab, bc, cd = m(a, b), m(b, c), m(c, d); abc, bcd = m(ab, bc), m(bc, cd); mid = m(abc, bcd)
    return [(a, ab, abc, mid), (mid, bcd, cd, d)]
def cross(p, u, q, v):
    d = u[0] * v[1] - u[1] * v[0]
    if abs(d) < 1e-6: return None
    k = ((q[0] - p[0]) * v[1] - (q[1] - p[1]) * v[0]) / d
    return (p[0] + u[0] * k, p[1] + u[1] * k)

def side(s, w, sign):
    """One side of a segment: the end points move out along the pen, the handles keep their direction and scale."""
    a, b, c, d = s; u, v = unit(a, b), unit(c, d)
    off = lambda p, t: (p[0] - sign * t[1] * w[0] / 2, p[1] + sign * t[0] * w[1] / 2)
    A, D = off(a, u), off(d, v); chord = math.hypot(d[0] - a[0], d[1] - a[1]) or 1; k = math.hypot(D[0] - A[0], D[1] - A[1]) / chord
    if (D[0] - A[0]) * (d[0] - a[0]) + (D[1] - A[1]) * (d[1] - a[1]) < 0: k = 0.02
    h1, h2 = math.hypot(b[0] - a[0], b[1] - a[1]) * k, math.hypot(d[0] - c[0], d[1] - c[1]) * k
    return (A, (A[0] + u[0] * h1, A[1] + u[1] * h1), (D[0] - v[0] * h2, D[1] - v[1] * h2), D)

def cap(p, t, w):
    """Half a round pen, from the left of direction t to the right of it."""
    l = (-t[1] * w[0] / 2, t[0] * w[1] / 2); f = (t[0] * w[0] / 2, t[1] * w[1] / 2); P = lambda a, b: (p[0] + l[0] * a + f[0] * b, p[1] + l[1] * a + f[1] * b)
    return [(P(1, 0), P(1, K), P(K, 1), P(0, 1)), (P(0, 1), P(-K, 1), P(-1, K), P(-1, 0))]

rev = lambda s: tuple(reversed(s))
def contours(s, w):
    if s[0] == "D":
        x, y, r = (float(v) for v in s.split()[1:]); r *= 0.62 + 0.38 * (w[0] / 74); return [drop(x, y, r)]
    seg, closed = parse(s)
    # a segment that bends is halved so that its sides stay true
    fine = []
    for q in seg:
        straight = abs((q[1][0] - q[0][0]) * (q[3][1] - q[0][1]) - (q[1][1] - q[0][1]) * (q[3][0] - q[0][0])) < 1 and abs((q[2][0] - q[0][0]) * (q[3][1] - q[0][1]) - (q[2][1] - q[0][1]) * (q[3][0] - q[0][0])) < 1
        fine += [q] if straight else split(q)
    if closed:
        return [[side(q, w, 1) for q in fine], [rev(side(q, w, -1)) for q in reversed(fine)]]
    # corners: a run ends at one and the next begins with its own round end
    runs = [[fine[0]]]
    for q in fine[1:]:
        u, v = unit(*runs[-1][-1][2:]), unit(*q[:2])
        if u[0] * v[0] + u[1] * v[1] < 0.985: runs.append([q])
        else: runs[-1].append(q)
    res = []
    for r in runs:
        left = [side(q, w, 1) for q in r]; right = [rev(side(q, w, -1)) for q in reversed(r)]
        res.append(left + cap(r[-1][3], unit(*r[-1][2:]), w) + right + cap(r[0][0], tuple(-v for v in unit(*r[0][:2])), w))
    return res

def drop(x, y, r):
    """The drop of Blood Icons: a circle whose top runs up into a point 1.7 radii above its middle."""
    top = (x, y + 1.7 * r); a = 0.62; s, c = math.sin(a), math.cos(a); lft, rgt = (x - r * c, y + r * s), (x + r * c, y + r * s)
    return [(top, (x + .16 * r, y + 1.38 * r), (rgt[0] - .34 * r * s, rgt[1] + .34 * r * c), rgt), (rgt, (rgt[0] + .30 * r * s, rgt[1] - .30 * r * c), (x + r, y + .27 * r), (x + r, y)),
            ((x + r, y), (x + r, y - K * r), (x + K * r, y - r), (x, y - r)), ((x, y - r), (x - K * r, y - r), (x - r, y - K * r), (x - r, y)),
            ((x - r, y), (x - r, y + .27 * r), (lft[0] - .30 * r * s, lft[1] - .30 * r * c), lft), (lft, (lft[0] + .34 * r * s, lft[1] + .34 * r * c), (x - .16 * r, y + 1.38 * r), top)]
