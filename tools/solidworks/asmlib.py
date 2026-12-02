from swlib import *
import pickle
import os
AN=os.environ.get("ASM","V7_RCAssembly_RevB")
asm=doc_by_path(REPO+AN+".SLDASM"); activate(asm)
REFS=pickle.load(open(os.environ.get("REFS","refs_v6b.pkl"),"rb")) if os.path.exists(os.environ.get("REFS","refs_v6b.pkl")) else {}
def comp(name):
    for c in asm.GetComponents(True):
        if c.Name2==name: return c
def box(name):
    b=comp(name).GetBox(False,False); return [round(v*1000,2) for v in b]
def s_ref(feat,cname,typ,append):
    return sel(asm,f"{feat}@{cname}@{AN}",typ,append,0)
def s_asm(feat,typ,append):
    return sel(asm,f"{feat}",typ,append,0)
def s_persist(key,append):
    e=VARIANT(pythoncom.VT_BYREF|pythoncom.VT_I4,0)
    pr=VARIANT(pythoncom.VT_ARRAY|pythoncom.VT_UI1,REFS[key][1])
    ent=asm.Extension.GetObjectByPersistReference3(pr,e)
    return ent.Select4(append,NULL)
def mate(name,typ,selectors,align=0,flip=False,dist=0.0,hi=0.0,lo=0.0,ratio=(1,1)):
    before=set(mate_feats())
    clear(asm)
    oks=[f(i>0) for i,f in enumerate(selectors)]
    err=byref_i4()
    m=asm.AddMate5(typ,align,flip,dist*MM,hi*MM,lo*MM,ratio[0],ratio[1],0,0,0,False,False,0,err)
    clear(asm)
    if m:
        new=[n for n in mate_feats() if n not in before]
        if len(new)==1: mate_feats()[new[0]].Name=name
        else: print("   !! could not identify new mate", new)
    asm.EditRebuild3
    print(f"  mate {name:28s} sel={oks} err={err.value} {'OK' if m else 'FAILED'}")
    return m
def mate_feats():
    out={}
    f=asm.FirstFeature
    while f:
        if f.GetTypeName2=="MateGroup":
            s=f.GetFirstSubFeature
            while s: out[s.Name]=s; s=s.GetNextSubFeature
        f=f.GetNextFeature
    return out
def last_mate():
    mf=mate_feats(); return list(mf.values())[-1] if mf else None
def del_mate(name):
    mf=mate_feats()
    if name in mf:
        mf[name].Select2(False,0); asm._FlagAsMethod("EditDelete"); asm.EditDelete(); clear(asm)
    asm.EditRebuild3
    return name not in mate_feats()
def mate_errors():
    out=[]
    for n,s in mate_feats().items():
        wv=VARIANT(pythoncom.VT_BYREF|pythoncom.VT_BOOL,False)
        code=s.GetErrorCode2(wv); warn=wv.value
        if code and not s.IsSuppressed: out.append((n,code,warn))
    return out


def xf(name):
    t = comp(name).Transform2.ArrayData
    return [t[0:3], t[3:6], t[6:9]], [v * 1000 for v in t[9:12]]


def flip_mate(name):
    s = mate_feats()[name]
    d = s.GetDefinition
    a0 = d.MateAlignment
    d.MateAlignment = 1 if a0 == 0 else 0
    ok = s.ModifyDefinition(d, asm, NULL)
    asm.EditRebuild3
    return a0, ok


def axes_ok(name, want):
    """want: dict local-axis-index -> world unit vector."""
    R, _ = xf(name)
    return all(sum(R[i][k] * v[k] for k in range(3)) > 0.999 for i, v in want.items())


def fix_orientation(name, want, mates):
    """Try flipping each listed mate (and pairs) until the component axes match."""
    import itertools
    if axes_ok(name, want):
        return True
    for r in (1, 2, 3):
        for combo in itertools.combinations(mates, r):
            for m in combo:
                flip_mate(m)
            if axes_ok(name, want) and not mate_errors():
                return True
            for m in combo:
                flip_mate(m)
    return False
