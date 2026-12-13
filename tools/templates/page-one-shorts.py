import json, sys, os
T = '/home/user/classkite-media/tools/templates/short-agency-system.html'
css = open(T).read().split('<style>')[1].split('</style>')[0]
css += '''.pop{transform-box:fill-box;transform-origin:center}
.ptag{font-size:26px;font-weight:800;letter-spacing:3px;color:#0A8F94;border:3px solid #15CDD2;padding:12px 20px;border-radius:999px;margin-right:16px;background:rgba(255,255,255,.7)}
.tr{display:flex;align-items:center}
#fold{position:absolute;right:0;top:0;width:120px;height:120px;z-index:8;background:linear-gradient(225deg,#DCE6F0 0 50%,#BAF0F2 50%);box-shadow:-8px 8px 18px rgba(0,52,99,.12)}
'''
def card(x, y, w, h, fill='#fff', rx=30, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'
def tick(x, y, r=40): return f'<g transform="translate({x},{y})"><circle r="{r}" fill="#15CDD2"/><path d="M{-r*.42} 0 l{r*.3} {r*.3} l{r*.62} {-r*.68}" stroke="#fff" stroke-width="{r*.22}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def cross(x, y, r=40): return f'<g transform="translate({x},{y})"><circle r="{r}" fill="#8EA2B5"/><path d="M{-r*.35} {-r*.35} L{r*.35} {r*.35} M{r*.35} {-r*.35} L{-r*.35} {r*.35}" stroke="#fff" stroke-width="{r*.2}" stroke-linecap="round"/></g>'
def txt(x, y, s, size=40, fill='#003463', anchor='middle', w=800): return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Inter" font-weight="{w}" font-size="{size}" fill="{fill}">{s}</text>'
def lines(x, y, n=2, w=300): return ''.join(card(x, y + i*34, w - i*60, 18, '#C9D6E2', 9) for i in range(n))
def ml(x, y, rows, size, fill, anchor='start', w=800, lh=1.2):
    return ''.join(txt(x, y + i*size*lh, r, size, fill, anchor, w) for i, r in enumerate(rows))

def swap(left, right):
    return (f'<g class="pop">{card(50,90,390,520,"rgba(255,255,255,.10)",30,"stroke=\"rgba(255,255,255,.25)\" stroke-width=\"3\"")}'
            f'{txt(90,160,"LEAVING",28,"#BAF0F2","start",800)}{cross(370,150,34)}{ml(90,260,left,36,"#fff")}</g>'
            f'<g class="pop">{card(480,90,390,520)}{txt(520,160,"TAKING",28,"#0A8F94","start",800)}{tick(800,150,34)}{ml(520,260,right,36,"#003463")}</g>')

def build(spec, out, page):
    sc = ''
    for i, (k, h, sub, svg) in enumerate(spec['scenes']):
        top = '1000px;height:640px' if sub else '880px;height:760px'
        subh = f'<div class="sub">{sub}</div>' if sub else ''
        sc += f'<div class="scene" id="s{i}"><div class="cap"><div class="kick">{k}</div><h1>{h}</h1>{subh}</div>\n<div class="panel" style="top:{top}"><svg width="920" height="760" viewBox="0 {-40 if sub else 0} 920 760">{svg}</svg></div></div>\n'
    n = len(spec['scenes'])
    ids = json.dumps([f's{i}' for i in range(n)] + ['end'])
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div id="stage"><div id="glow"></div><div id="fold"></div>
<div class="top"><div class="brand"><img src="logo.png">ClassKite</div><div class="tr" style="margin-right:60px"><span class="ptag">p.{page:02d}</span><div class="pill">{spec['pill']}</div></div></div>
{sc}<div class="foot"><div class="url">classkite.com</div><div class="chip">{spec['chip']}</div></div>
<div class="scene" id="end">
 <img src="logo.png" style="position:absolute;left:390px;top:520px;width:300px;height:300px;border-radius:66px">
 <div class="t" style="top:900px;font-size:112px;font-weight:800;letter-spacing:-3px">ClassKite</div>
 <div class="t" style="top:1060px;font-size:46px;font-weight:600;color:#BAF0F2">{spec['end']}</div>
 <div class="t" style="top:1240px;font-size:56px;font-weight:800"><span style="background:#15CDD2;color:#003463;padding:22px 52px;border-radius:70px">classkite.com</span></div>
</div><div id="bar"></div></div>
<script>
const D=JSON.parse(decodeURIComponent(location.hash.slice(1)||'{json.dumps([4]*(n+1))}'));
const IDS={ids};const ST=[0];D.forEach(d=>ST.push(ST[ST.length-1]+d));const DUR=ST[ST.length-1];window.DUR=DUR;
const ease=x=>x<0?0:x>1?1:1-Math.pow(1-x,3),cl=x=>Math.max(0,Math.min(1,x));
function render(t){{
 IDS.forEach((id,i)=>{{const a=ST[i],b=ST[i+1];let o=cl((t-a)/0.35)*cl((b-t)/0.35);if(i===0&&t<0.35)o=1;if(i===IDS.length-1&&t>b-0.35)o=1;
  const el=document.getElementById(id);el.style.opacity=o;const cap=el.querySelector('.cap');if(cap){{const k=ease((t-a)/0.6);cap.style.transform=`translateY(${{(1-k)*50}}px)`;}}
  const p=el.querySelector('.panel');if(p){{const k=ease((t-a-0.15)/0.7);p.style.transform=`translateY(${{(1-k)*80}}px)`;}}
  el.querySelectorAll('.pop').forEach((g,j)=>{{const k=ease((t-a-0.6-j*0.4)/0.5);g.style.opacity=k;g.style.transform=`scale(${{0.85+0.15*k}})`;}});}});
 const e=ease((t-ST[IDS.length-1])/0.6);document.querySelector('#end img').style.transform=`scale(${{0.8+0.2*e}})`;
 document.getElementById('bar').style.width=(t/DUR*1080)+'px';
}}
render(0);
</script></body></html>'''
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(html)

box = ('<g class="pop"><path d="M260 300 l200 -90 l200 90 l-200 90z" fill="#BAF0F2"/><path d="M260 300 v190 l200 90 v-190z" fill="#15CDD2"/>'
       '<path d="M660 300 v190 l-200 90 v-190z" fill="#0A8F94"/><path d="M260 300 l-60 -80 l200 -90 l60 80z" fill="#DFF7F8"/><path d="M660 300 l60 -80 l-200 -90 l-60 80z" fill="#DFF7F8"/></g>'
       + f'<g class="pop">{txt(460,660,"2026",64,"#fff")}</g>')
V07 = dict(pill='The Playbook', chip='Leaving <b>2026</b>', end='What are you leaving in 2026?', scenes=[
 ('Page Seven', 'Things I\'m leaving in <em>2026.</em>', '', box),
 ('Swap 1', 'Slides, out. My own <em>PDF,</em> in.', '', swap(['Copying my', 'worksheet into', 'a slide deck'], ['Teaching straight', 'from the PDF', 'I already have'])),
 ('Swap 2', 'Marking by hand, <em>out.</em>', '', swap(['Marking 30', 'identical quizzes', 'by hand'], ['Practice that', 'marks itself'])),
 ('Swap 3', 'Guessing, out. <em>Seeing,</em> in.', 'Live Student Grid: Teacher Plus', swap(['"Did everyone', 'get that?"'], ['Seeing who\'s', 'done and', 'who\'s stuck'])),
 ('Swap 4', 'The week-long wait, <em>out.</em>', '', swap(['Homework that', 'comes back a', 'week later'], ['Self-practice,', 'marked', 'instantly'])),
 ('Your turn', 'What are you leaving in <em>2026?</em>', '', f'<g class="pop">{card(170,170,580,300,"#fff",60)}<path d="M300 460 l-40 110 l140 -110z" fill="#fff"/>{txt(460,350,"Tell us below",56)}</g>'),
])
V07_VO = ["Things I'm leaving in twenty twenty-six.",
 "Copying my worksheet into a slide deck. Now I teach straight from the P D F I already have.",
 "Marking thirty identical quizzes by hand. Now the practice marks itself.",
 "Asking, did everyone get that? Instead, I can see who's done, and who's stuck.",
 "Homework that comes back a week later. Swapped for self-practice, marked instantly.",
 "What are you leaving behind this year?",
 "ClassKite. Find us at classkite dot com."]

page = lambda fill, ink, label: f'<g class="pop">{card(300,110,320,420,fill,20)}{lines(340,170,4,240) if fill=="#fff" else ""}{txt(460,500,label,40,ink)}</g>'
V13 = dict(pill='Happy New Year', chip='Page <b>One</b>', end='Happy New Year from ClassKite.', scenes=[
 ('Page Thirteen', 'Every term ends on a last <em>page.</em>', '', page('rgba(255,255,255,.14)', '#BAF0F2', 'The end')),
 ('2027', 'Every January starts on page <em>one.</em>', '', page('#fff', '#0067F8', 'p.1')),
 ('For now', 'Rest a little <em>longer.</em>', '', '<g class="pop"><path d="M460 140 L580 260 L460 450 L340 260 Z" fill="#15CDD2"/><path d="M460 140 L460 450 M340 260 L580 260" stroke="#003463" stroke-width="6"/><path d="M460 450 C 420 510, 500 550, 440 610" stroke="#BAF0F2" stroke-width="5" fill="none"/></g>'),
])
V13_VO = ["Every term ends on a last page.", "Every January starts on page one.", "Rest a little longer.", "We'll see you there. Happy New Year, from ClassKite."]

V14 = dict(pill='The Playbook', chip='Free for teachers <b>to start</b>', end='Free for teachers to start.', scenes=[
 ('Page Fourteen', 'Your first lesson back, in three <em>moves.</em>', '',
  ''.join(f'<g class="pop"><circle cx="{190+i*270}" cy="330" r="100" fill="{c}"/>{txt(190+i*270,365,str(i+1),100,"#fff")}</g>' for i, c in enumerate(['#0067F8', '#05A1D7', '#15CDD2']))),
 ('Move 1', 'A three-question <em>warm-up.</em>', 'Run it as a live practice. Answers are marked instantly.',
  ''.join(f'<g class="pop">{card(110,60+i*180,700,150)}<circle cx="190" cy="{135+i*180}" r="40" fill="#0067F8"/>{txt(190,149+i*180,"Q"+str(i+1),32,"#fff")}{lines(260,{0:110,1:290,2:470}[i],2,380)}{tick(730,135+i*180)}</g>' for i in range(3))),
 ('Move 2', 'Teach from your PDF. Start with the <em>hardest</em> question.', 'Names and scores on the Live Student Grid: Teacher Plus.',
  f'<g class="pop">{card(120,80,680,460,"#fff",26)}{lines(170,140,4,520)}<path d="M200 420 C 300 360, 420 470, 560 390" stroke="#0067F8" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
  + '<g class="pop"><path d="M640 300 l90 -90 l40 40 l-90 90 l-55 15z" fill="#15CDD2"/></g>'),
 ('Move 3', 'Hand the lesson back as <em>self-practice.</em>', 'Students revise from their dashboard while it stays open.',
  f'<g class="pop">{card(80,150,380,300,"#fff",28)}{lines(120,200,2,280)}{card(120,330,140,60,"#15CDD2",30)}{txt(190,372,"Yes",30)}</g>'
  + '<g class="pop"><path d="M490 300 h70" stroke="#15CDD2" stroke-width="14" stroke-linecap="round"/><path d="M545 270 l30 30 l-30 30" stroke="#15CDD2" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
  + '<g class="pop"><path d="M600 290 l120 -100 l120 100 v170 h-240z" fill="#15CDD2"/><rect x="690" y="370" width="60" height="90" rx="10" fill="#003463"/></g>'),
 ('That\'s a wrap', 'Page fourteen of <em>fourteen.</em>', 'Good luck on Monday.',
  ''.join(f'<g class="pop">{card(260+i*30,140+i*-20,340,420,"#fff" if i==2 else "rgba(255,255,255,.2)",20)}</g>' for i in range(3)) + f'<g class="pop">{txt(490,400,"p.14",80,"#0067F8")}</g>'),
])
V14_VO = ["Your first lesson back, in three moves.",
 "One. Start with a three-question warm-up on last term, run as a live practice. Answers are marked instantly.",
 "Two. Teach from your P D F on the Smart Board, starting with the question the class found hardest.",
 "Three. When the session ends, ClassKite asks if you want to hand the lesson back as a self-practice. Say yes. Students revise from their dashboard while it stays open.",
 "That's page fourteen of fourteen. Good luck on Monday.",
 "ClassKite. Free for teachers to start, at classkite dot com."]

W = '/home/user/build/vid'
for name, spec, vo, pg in [('p07', V07, V07_VO, 7), ('p13', V13, V13_VO, 13), ('p14', V14, V14_VO, 14)]:
    d = f'{W}/{name}'
    build(spec, f'{d}/short.html', pg)
    json.dump(vo, open(f'{d}/lines.json', 'w'))
    os.system(f'cp /home/user/classkite-media/tools/templates/logo.png {d}/')
print('ok')
