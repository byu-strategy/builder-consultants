"""Syllabus figure: Builder + Consultant. The hexagon (Builder Profile, six axes) and the
diamond (Consultant Profile, four axes), drawn as light radar charts in the same
orientation and axis order as the course's existing figures (images/ch01/builder-axes.svg,
images/ch01/consultant-diamond.png) and the AI Foundry mark (flat-top hexagon).
Writes images/hex-diamond.svg. Edit labels here and rerun."""
import math, os
NAVY, ROYAL, INK, MUTED, LINE, FILL = "#002E5D", "#0057B8", "#141414", "#5B6670", "#C9D4E0", "#E6EEF7"
W, H = 1000, 470
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Inter, Helvetica, Arial, sans-serif">',
     '<title>Builder plus consultant</title>',
     '<desc>Left, a hexagon radar chart, the Builder Profile (can you build it?), with six axes: Agentic Workflow, Discovery, '
     'Design, Launch and Learn, AI Systems, Application Architecture. Under it the word Builder. Right, a diamond radar chart, '
     'the Consultant Profile (can a client rely on you?), with four axes: Judgment, Communication, Ownership, Collaboration. '
     'Under it the words plus Consultant.</desc>',
     f'<rect width="{W}" height="{H}" fill="white"/>']
def t(x, y, s, size=16, fill=NAVY, weight=600, anchor="middle"):
    lines = s.split("|"); y0 = y - (len(lines)-1)*size*0.6
    spans = "".join(f'<tspan x="{x:.1f}" y="{y0 + k*size*1.2:.1f}">{ln}</tspan>' for k, ln in enumerate(lines))
    o.append(f'<text font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{spans}</text>')
def poly(pts, **a):
    attrs = " ".join(f'{k.replace("_","-")}="{v}"' for k, v in a.items())
    o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" {attrs}/>')
def radar(cx, cy, R, angs):
    outer = [(cx + R*math.cos(math.radians(a)), cy - R*math.sin(math.radians(a))) for a in angs]
    poly(outer, fill=FILL)
    for k in (0.25, 0.5, 0.75):
        poly([(cx + (x-cx)*k, cy + (y-cy)*k) for x, y in outer], fill="none", stroke=LINE, stroke_width=1.2, stroke_dasharray="4 4")
    for x, y in outer:
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1.2"/>')
    poly(outer, fill="none", stroke=NAVY, stroke_width=3, stroke_linejoin="round")
    return outer
# hexagon: flat top, corners at left and right (as in the Foundry mark and builder-axes.svg)
hx, hy, R = 245, 215, 112
hp = radar(hx, hy, R, [120, 60, 0, -60, -120, 180])
t(hp[0][0], hp[0][1]-34, "Agentic|Workflow")
t(hp[1][0], hp[1][1]-20, "Discovery")
t(hp[2][0]+16, hp[2][1]+6, "Design", anchor="start")
t(hp[3][0], hp[3][1]+30, "Launch|and Learn")
t(hp[4][0], hp[4][1]+30, "AI Systems")
t(hp[5][0]-16, hp[5][1]+6, "Application|Architecture", anchor="end")
# diamond: Judgment top, Communication right, Ownership bottom, Collaboration left (as in the Consultant Diamond)
dx, dy, D = 752, 215, 112
dp = radar(dx, dy, D, [90, 0, -90, 180])
t(dp[0][0], dp[0][1]-20, "Judgment")
t(dp[1][0]+16, dp[1][1]+6, "Communication", anchor="start")
t(dp[2][0], dp[2][1]+30, "Ownership")
t(dp[3][0]-16, dp[3][1]+6, "Collaboration", anchor="end")
# Builder + Consultant: the words sit in the centre of each shape, a plus between the shapes
def centre_word(x, y, word, w):
    o.append(f'<rect x="{x-w/2:.1f}" y="{y-24:.1f}" width="{w}" height="40" rx="6" fill="{FILL}"/>')
    t(x, y+7, word, 26, NAVY, 700)
centre_word(hx, hy, "Builder", 124)
centre_word(dx, dy, "Consultant", 160)
t(468, hy + 17, "+", 54, NAVY, 400)
t(hx, 438, "Builder Profile: can you build it?", 17, MUTED, 500)
t(dx, 438, "Consultant Profile: can a client rely on you?", 17, MUTED, 500)
o.append('</svg>')
out = os.path.join(os.path.dirname(__file__), "..", "images", "hex-diamond.svg")
open(out, "w").write("\n".join(o)); print(out)
