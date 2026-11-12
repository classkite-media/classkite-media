import json,sys
W4='/tmp/claude-0/-home-claude-classkite-media/266e38d9-d3d8-5602-bfeb-0b3e602a5b5d/scratchpad/w4/short/short.html'
css=open(W4).read().split('<style>')[1].split('</style>')[0]
css+='.pop{transform-box:fill-box;transform-origin:center}\n'
T='font-family="Inter" font-weight="800"'
def card(x,y,w,h,fill='#fff',rx=30,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'
tick=lambda x,y,r=40:f'<g transform="translate({x},{y})"><circle r="{r}" fill="#15CDD2"/><path d="M{-r*.42} 0 l{r*.3} {r*.3} l{r*.62} {-r*.68}" stroke="#fff" stroke-width="{r*.22}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def txt(x,y,s,size=40,fill='#003463',anchor='middle',w=800):return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Inter" font-weight="{w}" font-size="{size}" fill="{fill}">{s}</text>'
def lines(x,y,n=2,w=300):return ''.join(card(x,y+i*34,w-i*60,18,'#C9D6E2',9) for i in range(n))

S5=dict(pill='Lesson starter',end='Live practice is free on every plan.',chip='<b>Free</b> on every plan',scenes=[
 ('Lesson starter','Start with something <em>old.</em>','',
  ''.join(f'<g class="pop">{card(70+i*270,230,240,300)}{txt(190+i*270,330,l,34)}{txt(190+i*270,380,s,26,"#4A6178","middle",600)}{lines(110+i*270,430,2,160)}</g>' for i,(l,s) in enumerate([('Last month','older'),('Last week','recent'),('Yesterday','fresh')]))),
 ('Step 1','Three questions on <em>yesterday.</em>','Books closed. Everyone answers.',
  ''.join(f'<g class="pop">{card(110,80+i*170,700,140)}<circle cx="190" cy="{150+i*170}" r="40" fill="#0067F8"/>{txt(190,164+i*170,"Q"+str(i+1),34,"#fff")}{lines(260,{0:128,1:298,2:468}[i],2,420)}</g>' for i in range(3))),
 ('Step 2','Start Session sends it to <em>every device.</em>','',
  f'<g class="pop">{card(60,250,330,240,"#fff",26)}{txt(225,320,"Start Session",34)}{card(110,360,230,70,"#15CDD2",35)}{txt(225,407,"Start",30)}</g>'
  +f'<g class="pop"><path d="M410 370 h80" stroke="#15CDD2" stroke-width="14" stroke-linecap="round"/><path d="M470 340 l32 30 l-32 30" stroke="#15CDD2" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
  +''.join(f'<g class="pop"><rect x="{540+(i%2)*170}" y="{170+(i//2)*220}" width="140" height="190" rx="22" fill="#0B2540"/><rect x="{550+(i%2)*170}" y="{180+(i//2)*220}" width="120" height="170" rx="14" fill="#fff"/>{lines(565+(i%2)*170,215+(i//2)*220,3,90)}</g>' for i in range(4))),
 ('Instant marking','Answers are marked <em>instantly.</em>','A wrong answer is solved before moving on.',
  ''.join(f'<g class="pop">{card(110,60+i*180,700,150)}{lines(160,{0:110,1:290,2:470}[i],2,380)}{tick(720,135+i*180)}</g>' for i in range(3))),
 ('The research','Testing beats <em>re&#8209;reading.</em>','Roediger &amp; Karpicke, Psychological Science, 2006',
  f'<g class="pop">{card(80,90,360,440,"rgba(255,255,255,.12)")}{txt(260,190,"Re-read",44,"#fff")}<g transform="translate(200,250)"><path d="M0 0 h55 a10 10 0 0 1 10 10 v120 h-55 a10 10 0 0 0 -10 10z M120 0 h-45 a10 10 0 0 0 -10 10 v120 h45 a10 10 0 0 1 10 10z" fill="#BAF0F2"/></g>{txt(260,470,"remembered less",30,"#BAF0F2","middle",600)}</g>'
  +f'<g class="pop">{card(480,90,360,440)}{txt(660,190,"Tested",44)}{tick(660,320,70)}{txt(660,470,"remembered more",30,"#0A8F94","middle",700)}</g>'),
 ('Try it Monday','Five minutes. Three questions. <em>Every lesson.</em>','',
  f'<g class="pop"><circle cx="460" cy="320" r="210" fill="#fff"/><circle cx="460" cy="320" r="180" fill="none" stroke="#15CDD2" stroke-width="26" stroke-dasharray="1131" stroke-dashoffset="280" transform="rotate(-90 460 320)"/>{txt(460,350,"5:00",110)}</g>'),
])
S6=dict(pill='Feature',end='Gradebook: Teacher Plus &amp; School plan.',chip='Teacher Plus &amp; School',scenes=[
 ('Report cards','Report cards, without the <em>copy and paste.</em>','',
  ''.join(f'<g class="pop"><g transform="rotate({(i-1)*6} 460 330)">{card(290,90,340,460,"#fff",24)}{card(330,140,200,24,"#003463",12,"opacity=\".8\"")}{lines(330,200,4,260)}{card(330,400,260,90,"#EEF5FB",16)}</g></g>' for i in range(3))),
 ('The Gradebook','Every practice arrives <em>already marked.</em>','',
  f'{card(90,90,740,500)}'+''.join(f'<g class="pop"><circle cx="160" cy="{170+i*110}" r="26" fill="#BAF0F2"/>{card(205,160+i*110,170,20,"#C9D6E2",10)}'+''.join(tick(470+j*130,170+i*110,26) for j in range(3))+'</g>' for i in range(4))),
 ('Steps 1 and 2','Add your comment, then <em>preview.</em>','',
  f'<g class="pop">{card(120,70,460,560,"#fff",26)}{card(160,120,220,26,"#003463",13,"opacity=\".85\"")}{lines(160,190,3,360)}{card(160,330,380,170,"#EEF5FB",18)}{txt(180,375,"Comment",28,"#0067F8","start")}{lines(180,400,2,320)}</g>'
  +f'<g class="pop"><circle cx="720" cy="330" r="120" fill="#15CDD2"/><ellipse cx="720" cy="330" rx="74" ry="46" fill="none" stroke="#003463" stroke-width="12"/><circle cx="720" cy="330" r="22" fill="#003463"/></g>'),
 ('Step 3','Publish. The student is <em>told in ClassKite.</em>','',
  f'<g transform="translate(230,40)"><rect width="460" height="640" rx="44" fill="#0B2540"/><rect x="18" y="18" width="424" height="604" rx="30" fill="#fff"/>{lines(60,90,3,300)}</g>'
  +f'<g class="pop">{card(170,230,580,170,"#fff",28,"stroke=\"#15CDD2\" stroke-width=\"6\"")}{tick(260,315,44)}{txt(330,300,"New report card",36,"#003463","start")}{txt(330,350,"Read it or download the PDF",26,"#4A6178","start",600)}</g>'),
 ('Versions','Every card gets a <em>version number.</em>','Results change later? It is marked as needing revision.',
  f'<g class="pop">{card(110,120,320,400)}{txt(270,210,"v1",80,"#0067F8")}{lines(160,270,3,220)}</g>'
  +f'<g class="pop">{card(490,120,320,400)}{txt(650,210,"v2",80,"#0067F8")}{lines(540,270,3,220)}{card(520,420,260,64,"#FFF3DD",32,"stroke=\"#F5A623\" stroke-width=\"4\"")}{txt(650,462,"Needs revision",28,"#B86E00")}</g>'),
 ('Exports','PDFs for every student. <em>Excel</em> for the class.','',
  ''.join(f'<g class="pop"><path d="M{x} 130 h200 l80 80 v320 h-280z" fill="#fff"/><path d="M{x+200} 130 v80 h80" fill="#DDEBF6"/>{card(x+30,400,220,80,c,18)}{txt(x+140,453,l,40,"#fff")}{lines(x+40,250,3,200)}</g>' for x,c,l in [(160,'#F06A5E','PDF'),(500,'#0A8F94','XLSX')])),
])
def build(spec,out):
 sc=''
 for i,(k,h,sub,svg) in enumerate(spec['scenes']):
  top='880px;height:760px'
  if sub: top='1000px;height:640px'
  subh=f'<div class="sub">{sub}</div>' if sub else ''
  sc+=f'<div class="scene" id="s{i}"><div class="cap"><div class="kick">{k}</div><h1>{h}</h1>{subh}</div>\n<div class="panel" style="top:{top}"><svg width="920" height="760" viewBox="0 {-40 if sub else 0} 920 760">{svg}</svg></div></div>\n'
 n=len(spec['scenes'])
 ids=json.dumps([f's{i}' for i in range(n)]+['end'])
 html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div id="stage"><div id="glow"></div>
<div class="top"><div class="brand"><img src="logo.png">ClassKite</div><div class="pill">{spec['pill']}</div></div>
{sc}<div class="foot"><div class="url">classkite.com</div><div class="chip">{spec['chip']}</div></div>
<div class="scene" id="end">
 <img src="logo.png" style="position:absolute;left:390px;top:520px;width:300px;height:300px;border-radius:66px">
 <div class="t" style="top:900px;font-size:112px;font-weight:800;letter-spacing:-3px">ClassKite</div>
 <div class="t" style="top:1060px;font-size:46px;font-weight:600;color:#BAF0F2">{spec['end']}</div>
 <div class="t" style="top:1240px;font-size:56px;font-weight:800"><span style="background:#15CDD2;color:#003463;padding:22px 52px;border-radius:70px">classkite.com</span></div>
</div><div id="bar"></div></div>
<script>
const D=JSON.parse(decodeURIComponent(location.hash.slice(1)||'{json.dumps([5]*(n+1))}'));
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
 open(out,'w').write(html)
build(S5,sys.argv[1]+'/s5/short.html');build(S6,sys.argv[1]+'/s6/short.html')
