"""Small SolidWorks COM helper library (mm in, metres to API)."""
import math, pythoncom, win32com.client as w
from win32com.client import VARIANT

sw = w.GetActiveObject('SldWorks.Application')
REPO = "C:/Users/msong/projects/rc-car/"
MM = 0.001
NULL = VARIANT(pythoncom.VT_DISPATCH, None)


def P(path):
    return path.replace("/", chr(92))


def byref_i4():
    return VARIANT(pythoncom.VT_BYREF | pythoncom.VT_I4, 0)


def doc_by_path(path):
    return sw.GetOpenDocumentByName(P(path))


def activate(doc):
    e = byref_i4()
    sw.ActivateDoc3(doc.GetTitle, False, 0, e)
    return doc


def open_doc(path, typ):
    d = doc_by_path(path)
    if d:
        return d
    e, wn = byref_i4(), byref_i4()
    return sw.OpenDoc6(P(path), typ, 1, "", e, wn)


def save_as(doc, path, copy=False):
    e, wn = byref_i4(), byref_i4()
    ok = doc.Extension.SaveAs(P(path), 0, 1 | (2 if copy else 0), NULL, e, wn)
    return ok, e.value, wn.value


def save(doc):
    e, wn = byref_i4(), byref_i4()
    ok = doc.Save3(1, e, wn)
    return ok, e.value, wn.value


def new_part(path):
    tpl = sw.GetUserPreferenceStringValue(8)
    d = sw.NewDocument(tpl, 0, 0, 0)
    d.SetUnits(0, 0, 0, 2, False)  # mm
    ok = save_as(d, path)
    return d, ok


def sel(doc, name, typ, append=False, mark=0, x=0, y=0, z=0):
    return doc.Extension.SelectByID2(name, typ, x, y, z, append, mark, NULL, 0)


def clear(doc):
    doc.ClearSelection2(True)


def last_feature(doc):
    return doc.FeatureByPositionReverse(0)


def rename_last(doc, name):
    f = last_feature(doc)
    f.Name = name
    return f


def ref_plane(doc, base, offset_mm, name, flip=False):
    clear(doc)
    sel(doc, base, "PLANE", False, 0)
    c = 8 | (256 if flip else 0)  # distance (+ OptionFlip)
    f = doc.FeatureManager.InsertRefPlane(c, offset_mm * MM, 0, 0, 0, 0)
    if f is None:
        raise RuntimeError("ref plane failed " + name)
    f.Name = name
    clear(doc)
    return f


def ref_axis_planes(doc, p1, p2, name):
    clear(doc)
    sel(doc, p1, "PLANE", False, 0)
    sel(doc, p2, "PLANE", True, 0)
    ok = doc.InsertAxis2(True)
    f = last_feature(doc)
    f.Name = name
    clear(doc)
    return ok, f


class Sketch:
    """Open a sketch on a plane; add geometry in MODEL mm coordinates."""

    def __init__(self, doc, plane, name):
        self.doc, self.name = doc, name
        clear(doc)
        sel(doc, plane, "PLANE", False, 0)
        doc.SketchManager.InsertSketch(True)
        self.sm = doc.SketchManager
        self.sm.AddToDB = True
        self.sm.DisplayWhenAdded = False
        self.sk = self.sm.ActiveSketch
        mu = sw.GetMathUtility
        mu._FlagAsMethod("CreatePoint")
        self.mu = mu
        self.xf = self.sk.ModelToSketchTransform

    def s(self, p):
        arr = VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [p[0] * MM, p[1] * MM, p[2] * MM])
        q = self.mu.CreatePoint(arr)
        q._FlagAsMethod("MultiplyTransform")
        q = q.MultiplyTransform(self.xf)
        d = q.ArrayData
        return d[0], d[1]

    def line(self, a, b):
        (x1, y1), (x2, y2) = self.s(a), self.s(b)
        return self.sm.CreateLine(x1, y1, 0, x2, y2, 0)

    def cline(self, a, b):
        (x1, y1), (x2, y2) = self.s(a), self.s(b)
        return self.sm.CreateCenterLine(x1, y1, 0, x2, y2, 0)

    def poly(self, pts, close=True):
        n = len(pts)
        for i in range(n if close else n - 1):
            self.line(pts[i], pts[(i + 1) % n])

    def circle(self, c, r):
        x, y = self.s(c)
        return self.sm.CreateCircleByRadius(x, y, 0, r * MM)

    def arc(self, c, a, b, direction):
        (cx, cy), (x1, y1), (x2, y2) = self.s(c), self.s(a), self.s(b)
        return self.sm.CreateArc(cx, cy, 0, x1, y1, 0, x2, y2, 0, direction)

    def spline(self, pts):
        flat = []
        for p in pts:
            x, y = self.s(p)
            flat += [x, y, 0.0]
        arr = VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, flat)
        return self.sm.CreateSpline2(arr, True)

    def close(self):
        self.sm.AddToDB = False
        self.sm.DisplayWhenAdded = True
        self.sm.InsertSketch(True)
        f = last_feature(self.doc)
        f.Name = self.name
        return f


def _select_sketch(doc, sketch_name):
    clear(doc)
    sel(doc, sketch_name, "SKETCH", False, 0)


def extrude(doc, sketch_name, name, depth_mm, midplane=False, flip=False, merge=True):
    _select_sketch(doc, sketch_name)
    t1 = 6 if midplane else 0
    f = doc.FeatureManager.FeatureExtrusion3(True, False, flip, t1, 0, depth_mm * MM, 0,
                                             False, False, False, False, 0, 0, False, False,
                                             False, False, merge, True, True, 0, 0, False)
    if f is None:
        raise RuntimeError("extrude failed " + name)
    f.Name = name
    clear(doc)
    return f


def cut(doc, sketch_name, name, depth_mm=None, through_both=False, midplane=False, flip=False):
    _select_sketch(doc, sketch_name)
    sd, t2, d2 = True, 0, 0
    if through_both:
        sd, t1, t2, d, d2 = False, 1, 1, 0.01, 0.01
    elif midplane:
        t1, d = 6, depth_mm * MM
    else:
        t1, d = 0, depth_mm * MM
    f = doc.FeatureManager.FeatureCut4(sd, False, flip, t1, t2, d, d2, False, False, False, False,
                                       0, 0, False, False, False, False, False, True, True,
                                       True, True, False, 0, 0, False, False)
    if f is None:
        raise RuntimeError("cut failed " + name)
    f.Name = name
    clear(doc)
    return f


def revolve(doc, sketch_name, name, cut_=False):
    _select_sketch(doc, sketch_name)
    f = doc.FeatureManager.FeatureRevolve2(True, True, False, cut_, False, False, 0, 0,
                                           2 * math.pi, 0, False, False, 0, 0, 0, 0, 0,
                                           True, True, True)
    if f is None:
        raise RuntimeError("revolve failed " + name)
    f.Name = name
    clear(doc)
    return f


def bodies(doc):
    b = doc.GetBodies2(0, False)
    return list(b) if b else []


def volume_mm3(doc):
    v = 0.0
    for b in bodies(doc):
        mp = b.GetMassProperties(1.0)
        v += mp[3]
    return v * 1e9


def bbox_mm(doc):
    lo = [1e9] * 3
    hi = [-1e9] * 3
    for b in bodies(doc):
        bx = b.GetBodyBox()
        for i in range(3):
            lo[i] = min(lo[i], bx[i] * 1000)
            hi[i] = max(hi[i], bx[i + 3] * 1000)
    return [round(x, 3) for x in lo], [round(x, 3) for x in hi]


def delete_feature(doc, name):
    clear(doc)
    f = doc.FeatureByName(name)
    if f is None:
        return False
    f.Select2(False, 0)
    doc._FlagAsMethod("EditDelete")
    doc.EditDelete()
    clear(doc)
    return doc.FeatureByName(name) is None


def feature_errors(doc):
    out = []
    f = doc.FirstFeature
    while f:
        wv = VARIANT(pythoncom.VT_BYREF | pythoncom.VT_BOOL, False)
        try:
            code = f.GetErrorCode2(wv)
        except Exception as ex:
            code = "ERR:" + str(ex)
        warn = wv.value
        if code:
            out.append((f.Name, code, warn))
        f = f.GetNextFeature
    return out


# ---------- gear geometry ----------
def inv(a):
    return math.tan(a) - a


def involute_tooth_pts(m, z, pa_deg, backlash, n=10):
    """Return (left_flank, right_flank, r_root, r_tip) for a tooth centred on +X (polar angle 0)."""
    pa = math.radians(pa_deg)
    rp = m * z / 2
    rb = rp * math.cos(pa)
    ra = rp + m
    rf = rp - 1.25 * m
    s = math.pi * m / 2 - backlash
    psi = s / (2 * rp) + inv(pa)  # half-angle at base circle reference
    r0 = max(rb, rf)
    pts = []
    for i in range(n + 1):
        r = r0 + (ra - r0) * i / n
        ar = math.acos(min(1.0, rb / r))
        th = psi - inv(ar)
        pts.append((r, th))
    return pts, rf, ra, rb


def find_cyl_face(doc, center, r_mm, axis_idx=1, tol=0.02):
    """Face of a body whose cylinder radius = r_mm and axis passes through center (mm, part coords)."""
    for b in bodies(doc):
        for f in b.GetFaces():
            s = f.GetSurface
            if not s.IsCylinder:
                continue
            p = s.CylinderParams
            if abs(p[6] * 1000 - r_mm) > tol:
                continue
            o = [p[i] * 1000 for i in range(3)]
            ax = p[3:6]
            if abs(abs(ax[axis_idx]) - 1) > 1e-6:
                continue
            others = [i for i in range(3) if i != axis_idx]
            if all(abs(o[i] - center[i]) < tol for i in others):
                return f
    return None


def select_entity(ent, append=False, mark=0):
    sd = None
    return ent.Select4(append, NULL)


def plane_origin(feat):
    t = feat.GetSpecificFeature2.Transform.ArrayData
    return [round(t[9 + i] * 1000, 4) for i in range(3)]


def plane_at(doc, base, axis_idx, target_mm, name):
    """Offset plane from base so that its origin coordinate [axis_idx] == target (fixes flip)."""
    if abs(target_mm) < 1e-9:
        raise ValueError("use base plane")
    f = ref_plane(doc, base, abs(target_mm), name)
    o = plane_origin(f)
    if abs(o[axis_idx] - target_mm) > 1e-3:
        delete_feature(doc, name)
        f = ref_plane(doc, base, abs(target_mm), name, flip=True)
        o = plane_origin(f)
    assert abs(o[axis_idx] - target_mm) < 1e-3, (name, o)
    return f


def main_axis(doc):
    return ref_axis_planes(doc, "Front Plane", "Right Plane", "Axis_Main")


def d_profile(sk, y, r, flat, z_c=0.0):
    """D-shaped closed profile on a Top-parallel plane at height y; flat normal +X at x=flat."""
    h = math.sqrt(r * r - flat * flat)
    sk.line((flat, y, z_c - h), (flat, y, z_c + h))
    # long arc via its midpoint at (-r, 0): use 3-point arc
    (x1, y1), (x2, y2), (x3, y3) = sk.s((flat, y, z_c + h)), sk.s((-r, y, z_c)), sk.s((flat, y, z_c - h))
    return sk.sm.Create3PointArc(x1, y1, 0, x3, y3, 0, x2, y2, 0)
