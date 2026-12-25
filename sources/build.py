"""python build.py OUT: BloodMono[wght].ttf and .woff2, from letters.py."""
import sys, os
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.cu2qu import curves_to_quadratic
from fontTools.designspaceLib import DesignSpaceDocument, SourceDescriptor, AxisDescriptor, InstanceDescriptor
from fontTools import varLib, agl
from fontTools.ttLib import TTFont
from letters import G, LIGA
from pen import contours
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
PEN = {300: (54, 50), 400: (74, 68), 700: (126, 108)}   # width of an upright and of a level stroke
names = {}
for ch in G: names[ch] = agl.UV2AGL.get(ord(ch)) or f"uni{ord(ch):04X}"
def outlines(strokes):
    per = {w: [c for s in strokes for c in contours(s, p)] for w, p in PEN.items()}; pens = {w: TTGlyphPen(None) for w in PEN}
    for shapes in zip(*per.values()):
        assert len({len(c) for c in shapes}) == 1
        for w, c in zip(PEN, shapes): pens[w].moveTo(c[0][0])
        for segs in zip(*shapes):
            for w, q in zip(PEN, curves_to_quadratic([list(s) for s in segs], [0.6] * len(PEN))): pens[w].qCurveTo(*q[1:])
        for p in pens.values(): p.closePath()
    return {w: p.glyph(dropImpliedOnCurves=False) for w, p in pens.items()}
glyphs = {w: {".notdef": outlines(["M 120 0 L 120 710 L 480 710 L 480 0 L 120 0"])[w], "blank": TTGlyphPen(None).glyph()} for w in PEN}
wide = {}
for ch, strokes in G.items():
    o = outlines(strokes) if strokes else {w: TTGlyphPen(None).glyph() for w in PEN}
    for w in PEN: glyphs[w][names[ch]] = o[w]
LIGA = {k + ".liga": v for k, v in LIGA.items()}
for n, (text, strokes) in LIGA.items():
    o = outlines(strokes)
    for w in PEN: glyphs[w][n] = o[w]
order = list(glyphs[400]); cmap = {ord(ch): n for ch, n in names.items()}; cmap[0xA0] = "space"
# Two cells: the first becomes blank and the last draws the whole sign, moved back by one advance.
fea = "languagesystem DFLT dflt; languagesystem latn dflt;\nfeature calt {\n"
sign = set("-=<>!|:/+*&~^%#?.")
members = "@sign = [" + " ".join(names[c] for c in sorted(sign)) + "];\n"
look = ""
for n, (t, _) in LIGA.items():
    a, b = (names[c] for c in t)
    m = n[:-5]; look += f"lookup {m}_b {{ sub {b} by {n}; }} {m}_b;\nlookup {m}_a {{ sub {a} by blank; }} {m}_a;\n"
    fea += f"  lookup {m} {{\n    ignore sub @sign {a}' {b}';\n    ignore sub {a}' {b}' @sign;\n    sub {a}' lookup {m}_a {b}' lookup {m}_b;\n  }} {m};\n"
fea = members + look + fea + "} calt;\n"
fam = "Blood Mono"
def master(w):
    fb = FontBuilder(1000, isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap)
    g = dict(glyphs[w])
    for n in LIGA:   # draw to the left of the second cell
        from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
        x = g[n]; x.coordinates = GlyphCoordinates([(a - 600, b) for a, b in x.coordinates]); x.flags = x.flags
    fb.setupGlyf(g); fb.setupHorizontalMetrics({n: (600, getattr(fb.font["glyf"][n], "xMin", 0) if fb.font["glyf"][n].numberOfContours else 0) for n in order})
    fb.setupHorizontalHeader(ascent=960, descent=-260)
    fb.setupNameTable({"familyName": fam, "styleName": "Regular", "uniqueFontIdentifier": "BloodMono;0.1", "fullName": fam, "psName": "BloodMono-Regular", "version": "Version 0.100", "description": "Drawn as pen strokes for Blood Code.", "copyright": "Copyright (c) 2026 decocereus", "licenseDescription": "MIT License. Anyone may use, change and share this font if this notice and the licence text stay with it."})
    fb.setupOS2(fsType=0, version=4, sTypoAscender=960, sTypoDescender=-260, sTypoLineGap=0, usWinAscent=1000, usWinDescent=300, sxHeight=520, sCapHeight=710, usWeightClass=w, fsSelection=0xC0, xAvgCharWidth=600)
    fb.font["OS/2"].panose.bFamilyType = 2; fb.font["OS/2"].panose.bProportion = 9
    fb.setupPost(isFixedPitch=1, underlinePosition=-120, underlineThickness=60); fb.addOpenTypeFeatures(fea)
    for n in order:
        x = fb.font["glyf"][n]
        if x.numberOfContours > 0: x.flags[0] |= 0x40   # the strokes overlap
    p = f"{OUT}/.m{w}.ttf"; fb.save(p); return p
ds = DesignSpaceDocument(); ax = AxisDescriptor(); ax.name, ax.tag, ax.minimum, ax.default, ax.maximum = "Weight", "wght", 300, 400, 700; ds.addAxis(ax)
for w in PEN:
    s = SourceDescriptor(); s.path = master(w); s.name = f"m{w}"; s.location = {"Weight": w}; s.familyName = fam; s.styleName = str(w); ds.addSource(s)
for w, n in ((300, "Light"), (400, "Regular"), (500, "Medium"), (600, "Semibold"), (700, "Bold")):
    i = InstanceDescriptor(); i.location = {"Weight": w}; i.familyName = fam; i.styleName = n; ds.addInstance(i)
vf, *_ = varLib.build(ds); vf.save(f"{OUT}/BloodMono[wght].ttf"); vf.flavor = "woff2"; vf.save(f"{OUT}/BloodMono.woff2")
for w in PEN: os.remove(f"{OUT}/.m{w}.ttf")
print(len(order), "glyphs", os.path.getsize(f"{OUT}/BloodMono[wght].ttf"), os.path.getsize(f"{OUT}/BloodMono.woff2"))
