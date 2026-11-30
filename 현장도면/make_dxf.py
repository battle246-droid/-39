import ezdxf
from ezdxf.enums import TextEntityAlignment as A

doc = ezdxf.new("R2013", setup=True, units=4)  # 4 = mm
doc.header["$INSUNITS"] = 4
msp = doc.modelspace()
doc.styles.new("KOR", dxfattribs={"font": "malgun.ttf"})

L = {  # name: (color, linetype, lineweight)
 "C-원지반":(8,"Continuous",25), "C-치환경계":(1,"Continuous",50), "C-노상계획면":(5,"Continuous",50),
 "C-층구분":(7,"Continuous",25), "C-층다짐선":(8,"DASHED",18),
 "H-토사성토":(30,"Continuous",13), "H-암성토":(8,"Continuous",13), "H-원지반":(9,"Continuous",13),
 "D-치수":(7,"Continuous",18), "T-문자":(7,"Continuous",18), "T-노트":(7,"Continuous",18), "T-인출선":(7,"Continuous",18),
}
for n,(c,lt,lw) in L.items():
    doc.layers.add(n, color=c, linetype=lt, lineweight=lw)
doc.header["$LTSCALE"] = 50

# ---- geometry (mm, 1:1) ----
B, D, S = 6000, 800, 300          # 굴착 상단폭(가정), 깊이, 법면 수평거리(가정)
T_SOIL = 200
def xl(y): return S*(-y)/D        # left slope x at depth y (y<=0)
def xr(y): return B - S*(-y)/D
y_r = -T_SOIL
EXT, GB = 1500, -1300             # 원지반 표현 범위

# 원지반 해치 (굴착부 제외: 좌/우/하부)
def hatch(layer, pts, pat, scale, angle=0, color=None):
    h = msp.add_hatch(color=color or 256, dxfattribs={"layer": layer})
    h.set_pattern_fill(pat, scale=scale, angle=angle)
    h.paths.add_polyline_path(pts, is_closed=True)
    return h
hatch("H-원지반", [(-EXT,0),(0,0),(S,-D),(B-S,-D),(B,0),(B+EXT,0),(B+EXT,GB),(-EXT,GB)], "EARTH", 25, 45)
hatch("H-암성토", [(xl(y_r),y_r),(xr(y_r),y_r),(B-S,-D),(S,-D)], "GRAVEL", 25)
hatch("H-토사성토", [(0,0),(B,0),(xr(y_r),y_r),(xl(y_r),y_r)], "AR-SAND", 6)

# lines
msp.add_lwpolyline([(-EXT,0),(B+EXT,0)], dxfattribs={"layer":"C-노상계획면"})
msp.add_lwpolyline([(0,0),(S,-D),(B-S,-D),(B,0)], dxfattribs={"layer":"C-치환경계"})
msp.add_line((xl(y_r),y_r),(xr(y_r),y_r), dxfattribs={"layer":"C-층구분"})
for k in (1,2):
    y = y_r - k*(D-T_SOIL)/3
    msp.add_line((xl(y),y),(xr(y),y), dxfattribs={"layer":"C-층다짐선"})
msp.add_lwpolyline([(-EXT,GB),(B+EXT,GB)], dxfattribs={"layer":"C-원지반"})

# ---- dimensions (meters shown) ----
ds = doc.dimstyles.new("DIM-M")
ds.dxf.dimtxt=110; ds.dxf.dimasz=90; ds.dxf.dimexe=60; ds.dxf.dimexo=40; ds.dxf.dimgap=40
ds.dxf.dimlfac=0.001; ds.dxf.dimdec=2; ds.dxf.dimzin=0; ds.dxf.dimtxsty="KOR"; ds.dxf.dimtad=1; ds.dxf.dimdsep=46
def vdim(x, y1, y2):
    d = msp.add_linear_dim(base=(x, (y1+y2)/2), p1=(B+EXT, y1), p2=(B+EXT, y2), angle=90,
                           dimstyle="DIM-M", dxfattribs={"layer":"D-치수"})
    d.render()
vdim(B+EXT+450, 0, y_r)
vdim(B+EXT+450, y_r, -D)
vdim(B+EXT+1050, 0, -D)
msp.add_line((B,y_r),(B+EXT,y_r),dxfattribs={"layer":"D-치수"})
msp.add_line((B-S,-D),(B+EXT,-D),dxfattribs={"layer":"D-치수"})
hd = msp.add_linear_dim(base=(B/2, 650), p1=(0,0), p2=(B,0), dimstyle="DIM-M", dxfattribs={"layer":"D-치수"})
hd.render()

def txt(s, x, y, h=120, layer="T-문자", align=A.LEFT, color=256):
    t = msp.add_text(s, height=h, dxfattribs={"layer":layer, "style":"KOR", "color":color})
    t.set_placement((x,y), align=align); return t

txt("굴착 상단폭 (가정, 현장 여건에 따름)", B/2, 850, 90, align=A.BOTTOM_CENTER)
txt("▽ 노상 계획면 (재형성)", -EXT, 60, 120, color=5)
msp.add_lwpolyline([(1200,-D),(1200,GB-150),(1350,GB-150)],dxfattribs={"layer":"T-인출선","color":1})
txt("굴착 바닥면 (원지반 -0.80m) - 감리 확인 후 성토", 1400, GB-190, 100, color=1)
txt("원지반 (지지력 불량)", B+EXT-1300, GB-190, 100)
# leaders
def leader(px,py,tx,ty,l1,l2):
    msp.add_lwpolyline([(px,py),(tx,ty),(tx+2600,ty)], dxfattribs={"layer":"T-인출선"})
    msp.add_circle((px,py), 25, dxfattribs={"layer":"T-인출선"})
    txt(l1, tx+50, ty+40, 120)
    txt(l2, tx+50, ty-150, 85)
leader(1500,-100, 900, 1500, "① 토사 성토 t=0.20m", "노상면 재형성·층다짐·계획고/횡단경사 정리")
leader(3800,-500, 3700, 1500, "② 암성토 t=0.60m", "층다짐·공극은 토사 유실 없게 관리")

# title
txt("노상 불량구간 치환 단면도", -EXT, 2350, 260)
txt("원지반 -0.80m 절토 → 암성토 0.60m + 토사 0.20m (감리단 협의)   S=1:1(mm), 폭·법면경사는 가정값", -EXT, 2080, 110)

# notes
notes = ("※ 노상 불량구간 치환 (감리단 협의, 20○○.○○.○○)\\P"
 "1. 구간 : STA. ○○+○○○ ~ ○○+○○○ (L = ○○ m)\\P"
 "2. 사유 : 노상 다짐 후 장비 주행 시 침하(소성변형) 발생, 원지반 지지력 부족\\P"
 "3. 조치 : 원지반 -0.80 m 절토 → 암성토 0.60 m → 토사 0.20 m 노상 재형성\\P"
 "4. 성토는 층별 포설·다짐하며, 층 두께·다짐 기준은 공사시방서에 따름\\P"
 "5. 검측 : 굴착 바닥면 → 암성토 완료 → 노상면 완료 단계별 감리 검측\\P"
 "6. 굴착 상단폭·법면 경사는 가정값이며 현장 여건에 따름")
m = msp.add_mtext(notes, dxfattribs={"layer":"T-노트","style":"KOR","char_height":110,"width":7000})
m.set_location((-EXT, -1850))
msp.add_lwpolyline([(-EXT-100,-1750),(-EXT+7300,-1750),(-EXT+7300,-3150),(-EXT-100,-3150)], close=True, dxfattribs={"layer":"T-노트"})

# legend
lx, ly = 6400, -1850
txt("범 례", lx, ly, 130)
items=[("AR-SAND",6,"토사 성토 (노상)"),("GRAVEL",25,"암성토 (암버력)"),("EARTH",25,"원지반")]
for i,(pat,sc,lab) in enumerate(items):
    y = ly-350-i*320
    msp.add_lwpolyline([(lx,y),(lx+500,y),(lx+500,y+220),(lx,y+220)], close=True, dxfattribs={"layer":"T-노트"})
    hatch({"AR-SAND":"H-토사성토","GRAVEL":"H-암성토","EARTH":"H-원지반"}[pat], [(lx,y),(lx+500,y),(lx+500,y+220),(lx,y+220)], pat, sc, 45 if pat=="EARTH" else 0)
    txt(lab, lx+600, y+60, 100)
y = ly-350-3*320
msp.add_line((lx,y+110),(lx+500,y+110), dxfattribs={"layer":"C-치환경계"})
txt("굴착(치환) 경계", lx+600, y+60, 100)

out = "/home/user/-39/현장도면/노상치환_단면도.dxf"
doc.saveas(out, encoding="utf-8")
print(out)
# audit
d2 = ezdxf.readfile(out); a = d2.audit(); print("errors", len(a.errors), "fixes", len(a.fixes))
