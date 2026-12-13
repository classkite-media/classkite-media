#!/usr/bin/env python3
"""Generate the "Page One" campaign artboards (20 Dec 2026 - 2 Jan 2027)."""
import sys
head = open('/home/user/build/head.html').read()
out = sys.argv[1]

CSS = """
<style>
/* Page One campaign device: page tag + folded corner */
.fold{position:absolute;right:0;top:0;width:96px;height:96px;z-index:5;background:linear-gradient(225deg,#DCE6F0 0 50%,#BAF0F2 50%);box-shadow:-6px 6px 14px rgba(0,52,99,.12)}
.dark .fold{background:linear-gradient(225deg,#00264A 0 50%,#BAF0F2 50%)}
.ptag{font-size:20px;font-weight:800;letter-spacing:2px;color:#0A8F94;border:2.5px solid #15CDD2;padding:9px 16px;border-radius:999px;margin-right:14px;background:rgba(255,255,255,.6)}
.dark .ptag{color:#15CDD2;background:transparent}
.tr{display:flex;align-items:center;margin-right:40px}
.dark .kick{color:#15CDD2}
.n2{font-size:24px;font-weight:700;color:var(--slate)}
.dark .n2,.dark .swipe{color:#BAF0F2}
.h2{margin:0;font-size:74px;line-height:1.04;font-weight:800;letter-spacing:-2.5px;color:var(--navy)}
.h2 em{font-style:normal;color:var(--blue)}
.body{font-size:42px;line-height:1.38;font-weight:500;color:var(--ink)}
.body b{font-weight:800;color:var(--navy)}
.srcline{margin-top:34px;border-top:2px solid var(--line);padding-top:26px;font-size:25px;line-height:1.4;color:var(--slate);font-weight:600}
.srcline b{display:block;color:#0A8F94;letter-spacing:2px;text-transform:uppercase;font-size:21px;margin-bottom:6px}
.bigc{position:absolute;left:72px;right:72px;top:470px;bottom:170px;border-radius:40px;background:#fff;border:2px solid var(--line);padding:64px 70px;display:flex;flex-direction:column;justify-content:center}
.headc{position:absolute;left:72px;right:72px;top:200px}
.spine{flex:1;height:100%;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:26px 0;color:#fff;font-weight:800}
.spine .v{writing-mode:vertical-rl;transform:rotate(180deg);font-size:30px;letter-spacing:1px}
.spine .k{font-size:34px}
.ans{display:flex;align-items:center;gap:26px;background:#fff;border-radius:24px;padding:22px 30px;margin-bottom:20px}
.ans .L{flex:none;width:72px;height:72px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800;color:#fff}
.ans .t{font-size:36px;font-weight:800;letter-spacing:-.6px;color:var(--navy)}
.ans .s{font-size:24px;font-weight:600;color:var(--slate);margin-top:4px}
.conf{flex:1;border-radius:26px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:26px}
.conf .L{width:96px;height:96px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:48px;font-weight:800;color:#fff}
.conf .t{font-size:30px;font-weight:800;color:var(--navy)}
.ruled{background:#fff;border-radius:28px;position:absolute;inset:46px;background-image:repeating-linear-gradient(#fff 0 86px,#BAF0F2 86px 89px);padding:30px 60px}
.ruled .ln{height:89px;display:flex;align-items:flex-end;padding-bottom:12px;font-size:40px;font-weight:700;color:var(--navy)}
.ruled .num{position:static;font-size:40px;font-weight:800;color:#15CDD2;margin-right:24px}
.cursor{display:inline-block;width:6px;height:52px;background:#0067F8;margin-left:8px;vertical-align:-8px}
.slip{position:absolute;left:110px;right:110px;top:470px;height:640px;background:#FBFCFE;border-radius:14px;transform:rotate(-2.2deg);box-shadow:0 30px 60px rgba(0,0,0,.35);padding:56px 64px;color:var(--navy)}
.slip h3{margin:0 0 6px;font-size:26px;letter-spacing:4px;text-transform:uppercase;color:#0A8F94}
.slip .t{font-size:40px;line-height:1.5;font-weight:600}
.slip .blank{display:inline-block;width:250px;border-bottom:3px solid var(--navy);height:34px}
.slip .sig{font-family:"Brush Script MT","Segoe Script",cursive;font-style:italic;font-size:58px;color:#0A8F94;margin-top:22px}
.slip .tear{position:absolute;left:0;right:0;bottom:96px;border-top:4px dashed #9DB7CE}
.slip .stub{position:absolute;left:64px;right:64px;bottom:30px;font-size:24px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--slate)}
.cols2{display:flex;gap:26px;height:100%;padding:46px}
.cols2 .c{flex:1;border-radius:26px;background:#fff;padding:36px 34px}
.cols2 h4{margin:0 0 22px;font-size:24px;letter-spacing:2.5px;text-transform:uppercase;font-weight:800}
.cols2 .li2{font-size:30px}
.blk{width:58px;height:58px;border-radius:14px;display:inline-flex;align-items:center;justify-content:center;font-size:32px;font-weight:800;color:#fff;margin:4px}
.res{display:flex;align-items:center;gap:24px;background:#fff;border-radius:20px;padding:15px 28px;margin-bottom:13px;font-size:31px;font-weight:700;color:#8EA2B5}
.res span.x{text-decoration:line-through;text-decoration-color:#15CDD2;text-decoration-thickness:5px}
.res .n{flex:none;width:52px;height:52px;border-radius:50%;background:#15CDD2;color:#003463;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800}
.bigc .steps li{font-size:42px;margin-bottom:40px}
.bigc .steps li .n{width:64px;height:64px;font-size:30px}
.lab2{font-size:24px;font-weight:800;letter-spacing:3px;text-transform:uppercase;color:var(--sky);margin-bottom:22px}
</style>
"""

LOGO = '<div class="brand"><img src="logo.png">ClassKite</div>'

def top(page, pill, pcls=''):
    return (f'<div class="fold"></div><div class="top">{LOGO}<div class="tr"><span class="ptag">p.{page:02d}</span>'
            f'<div class="pill {pcls}">{pill}</div></div></div>')

def foot(left='classkite.com', right=''):
    return f'<div class="foot"><div class="url">{left}</div>{right}</div>'

def chip(t):
    return f'<div class="chip">{t}</div>'

def swipe(i, n):
    return f'<div class="swipe">{i}/{n} &nbsp;Swipe →</div>' if i < n else f'<div class="n2">{i}/{n}</div>'

def slide(aid, page, pill, pcls, i, n, kick, h2, body, src=None, right=None, dark=False):
    s = f'<div class="srcline"><b>Source</b>{src}</div>' if src else ''
    r = right if right is not None else swipe(i, n)
    return (f'<div class="ab{" dark" if dark else ""}" id="{aid}">{top(page,pill,pcls)}'
            f'<div class="headc"><div class="kick">{kick}</div><h2 class="h2">{h2}</h2></div>'
            f'<div class="bigc">{body}{s}</div>{foot(right=r)}</div>\n')

def steps(items):
    return '<ul class="steps">' + ''.join(f'<li><span class="n">{k+1}</span><span>{t}</span></li>' for k, t in enumerate(items)) + '</ul>'

def cover(aid, page, pill, pcls, kick, h1, sub, panel, panel_h, right, dark=True, head_top=200):
    return (f'<div class="ab{" dark" if dark else ""}" id="{aid}">{top(page,pill,pcls)}'
            f'<div class="head" style="top:{head_top}px"><div class="kick">{kick}</div><h1>{h1}</h1>'
            f'{f"<div class=sub>{sub}</div>" if sub else ""}</div>'
            f'<div class="panel" style="height:{panel_h}px">{panel}</div>{foot(right=right)}</div>\n')

A = []
DARKPANEL = 'background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.16)'

# ---------- p.01 permission slip (IG/FB) ----------
A.append(f'''<div class="ab dark" id="p01">{top(1,'Common Room','poll')}
<div class="head" style="top:200px"><div class="kick">Page One · Official paperwork</div><h1>Your permission slip to close the <em>laptop.</em></h1></div>
<div class="slip"><h3>Permission slip</h3>
<div class="t">I, <span class="blank"></span>, have permission to close the laptop, ignore the marking pile and rest until January.</div>
<div class="sig">Signed, ClassKite</div><div class="tear"></div><div class="stub">Return to: page one, January</div></div>
{foot(right=chip('Tag a colleague who <b>needs this</b>'))}</div>
''')

# ---------- p.02 pretesting carousel (6) ----------
P, PL, PC, N = 2, 'Staffroom Science', 'insight', 6
cards = ''.join(f'<div class="ans" style="flex:1;margin:0;flex-direction:column;align-items:flex-start;gap:14px;padding:28px"><div class="L" style="background:{c}">Q{k}</div><div class="t">?</div><div class="s">Before the lesson</div></div>' for k, c in [(1,'#0067F8'),(2,'#05A1D7'),(3,'#15CDD2')])
A.append(cover('p02-01', P, PL, PC, 'Page One · Research for January', 'Start January with a test they\'re meant to <em>fail.</em>',
               'What one study found, and how to try it in your first lesson back.',
               f'<div class="in" style="gap:22px;padding:40px">{cards}</div>', 380, swipe(1, N)))
A.append(slide('p02-02', P, PL, PC, 2, N, 'The finding', 'Trying first helped people remember <em>more.</em>',
    '<div class="body">In five experiments, adults who answered questions about a text <b>before</b> reading it remembered more afterwards than people given extra reading time. It held even for questions they first got wrong.</div>',
    src='Richland, Kornell &amp; Kao (2009), Journal of Experimental Psychology: Applied'))
A.append(slide('p02-03', P, PL, PC, 3, N, 'Why it matters', 'A wrong first guess isn\'t <em>wasted.</em>',
    '<div class="quote" style="font-size:46px">Unsuccessful attempts to recall an answer can still help later learning.</div><div class="src">The authors\' conclusion, in our words</div>'))
A.append(slide('p02-04', P, PL, PC, 4, N, 'Try it · Step 1', 'Three questions <em>before</em> you teach.',
    steps(['On the new topic, at the start of the lesson.', 'No marks. Nothing is recorded against them.', 'Tell the class wrong answers are expected.'])))
A.append(slide('p02-05', P, PL, PC, 5, N, 'Try it · Step 2', 'Teach. Then ask the same three <em>again.</em>',
    steps(['Teach the topic as planned.', 'End the lesson with the same three questions.', 'Compare: what moved, and what still needs work?'])))
A.append(slide('p02-06', P, PL, PC, 6, N, 'Honest note', 'Treat it as an <em>experiment.</em>',
    '<div class="body">The study used adult readers, not Grade 6-12 classes. In ClassKite, put the three questions in a practice and run it live. <b>Answers are marked instantly.</b></div>',
    right=chip('Live practice: <b>free on every plan</b>')))

# ---------- p.03 reading list carousel (7) ----------
P, PL, PC, N = 3, 'The Playbook', '', 7
reads = [
 ('The complete ClassKite guide for teachers', 'From your first class to live insight, every step in order.'),
 ('Quiz conditions, honestly', 'Discouraging AI shortcuts in class quizzes, and why a flag is a conversation, not a verdict.'),
 ('What auto-marking can (and can\'t) do', 'Where instant marking saves time, and where your judgement still matters.'),
 ('Annotate once, reuse next year', 'A marked-up lesson workflow. The one to read before January if you teach from PDFs.'),
 ('Exit tickets that mark themselves', 'Quick checks for understanding before the bell.'),
 ('AI drafts, teacher decides', 'Why reviewing AI drafts beats auto-generated quizzes.'),
]
cols = ['#0067F8', '#05A1D7', '#15CDD2', '#0A8F94', '#BAF0F2', '#FFFFFF']
sp = ''.join(f'<div class="spine" style="background:{c};color:{"#003463" if c in ("#BAF0F2","#FFFFFF") else "#fff"}"><div class="k">{k+1}</div><div class="v">{lab}</div></div>' for k, (c, (t, _), lab) in enumerate(zip(cols, reads, ['Teacher guide','Quiz conditions','Auto-marking','Annotate once','Exit tickets','AI drafts'])))
A.append(cover('p03-01', P, PL, PC, 'Page One · Holiday reading', 'Six ClassKite reads for a slow <em>afternoon.</em>',
               'A short reading list from the ClassKite blog.', f'<div class="in" style="gap:18px;padding:44px 50px">{sp}</div>', 520, swipe(1, N)))
for k, (t, why) in enumerate(reads):
    A.append(slide(f'p03-{k+2:02d}', P, PL, PC, k+2, N, f'Read {k+1} of 6', t,
        f'<div class="body">{why}</div><div class="srcline"><b>Where</b>classkite.com/blog</div>'))

# ---------- p.04 poll ----------
opts = [('A', '#15CDD2', 'Fully off', 'The laptop is in a drawer'), ('B', '#05A1D7', 'A little planning, then off', 'An hour or two, tops'),
        ('C', '#0067F8', 'Finishing the marking pile', 'It won\'t mark itself'), ('D', '#003463', 'Planning January properly', 'Page one is ready')]
an = ''.join(f'<div class="ans"><div class="L" style="background:{c}">{l}</div><div><div class="t">{t}</div><div class="s">{s}</div></div></div>' for l, c, t, s in opts)
A.append(f'''<div class="ab" id="p04">{top(4,'Common Room','poll')}
<div class="head"><div class="kick">Be honest</div><h1>What does your break <em>actually</em> look like?</h1></div>
<div class="panel" style="height:640px"><div class="in" style="display:block;padding:48px 52px">{an}</div></div>
{foot(right=chip('Reply with a <b>letter</b>'))}</div>
''')

# ---------- p.05 hypercorrection ----------
cf = ''.join(f'<div class="conf"><div class="L" style="background:{c}">{n}</div><div class="t">{t}</div></div>' for n, c, t in [(1, '#15CDD2', 'Guessing'), (2, '#05A1D7', 'Fairly sure'), (3, '#0067F8', 'Certain')])
A.append(f'''<div class="ab" id="p05-01">{top(5,'Staffroom Science','insight')}
<div class="head"><div class="kick">A 10-second routine</div><h1>The confident wrong answer is the one worth <em>catching.</em></h1></div>
<div class="panel" style="height:560px"><div class="in" style="flex-direction:column;align-items:stretch;gap:24px;padding:46px 52px">
<div style="color:#BAF0F2;font-size:30px;font-weight:700">Before you reveal the answer, ask: <span style="color:#fff">"How sure are you?"</span></div>
<div style="display:flex;gap:22px;flex:1">{cf}</div>
<div style="color:#fff;font-size:30px;font-weight:700">Then correct the confident mistakes out loud.</div></div></div>
{foot(right=chip('Butterfield &amp; Metcalfe, <b>2001</b>'))}</div>
''')
A.append(slide('p05-02', 5, 'Staffroom Science', 'insight', 2, 2, 'The finding', 'Confident errors were more likely to be <em>fixed.</em>',
    '<div class="body">When people were corrected, the errors they had made with <b>high confidence</b> were more likely to be fixed than the ones they had guessed.</div>',
    src='Butterfield &amp; Metcalfe (2001), Journal of Experimental Psychology: Learning, Memory, and Cognition', right=chip('ClassKite practice: <b>marked instantly</b>')))

# ---------- p.06 greeting (IG/FB) ----------
kite = '''<svg viewBox="0 0 936 640" width="100%" height="100%"><g fill="#fff" opacity=".8">
<circle cx="90" cy="90" r="4"/><circle cx="210" cy="180" r="3"/><circle cx="330" cy="70" r="5"/><circle cx="160" cy="400" r="3"/><circle cx="820" cy="120" r="4"/><circle cx="760" cy="300" r="3"/><circle cx="880" cy="480" r="5"/><circle cx="420" cy="520" r="3"/><circle cx="60" cy="560" r="4"/></g>
<path d="M560 110 L680 230 L560 420 L440 230 Z" fill="#15CDD2"/><path d="M560 110 L560 420 M440 230 L680 230" stroke="#003463" stroke-width="6"/>
<path d="M560 420 C 520 480, 600 520, 540 580 S 470 620, 430 640" stroke="#BAF0F2" stroke-width="5" fill="none"/>
<g fill="#BAF0F2"><circle cx="545" cy="470" r="8"/><circle cx="570" cy="530" r="8"/><circle cx="510" cy="595" r="8"/></g></svg>'''
A.append(f'''<div class="ab dark" id="p06">{top(6,'Inside ClassKite','trust')}
<div class="head"><div class="kick">From all of us at ClassKite</div><h1>However you're spending today: thank you for this <em>term.</em></h1></div>
<div class="panel" style="height:560px;{DARKPANEL}">{kite}</div>
{foot(right=chip('Celebrating, resting or <b>still teaching</b>'))}</div>
''')

# ---------- p.08 one word (IG/FB) ----------
A.append(f'''<div class="ab" id="p08">{top(8,'Common Room','poll')}
<div class="head"><div class="kick">Page One · 2027</div><h1>Your 2027 classroom in one <em>word.</em></h1></div>
<div class="panel" style="height:620px"><div class="ruled" style="z-index:1">
<div class="ln" style="color:#4A6178;font-size:30px">Ours:</div><div class="ln" style="font-size:56px">clearer</div>
<div class="ln" style="color:#4A6178;font-size:30px">Yours:</div><div class="ln"><span class="cursor"></span></div></div></div>
{foot(right=chip('One word in the <b>comments</b>'))}</div>
''')

# ---------- p.09 January set-up carousel (8) ----------
P, PL, PC, N = 9, 'The Playbook', '', 8
setup_panel = '''<div class="in" style="gap:30px;padding:46px">
<div class="card" style="flex:1;padding:34px 30px"><div class="lab2">Last term</div><div style="font-size:36px;font-weight:800">Grade 8 Science</div><div style="margin-top:18px;font-size:26px;color:#4A6178;font-weight:600">Topics, sections, PDFs, questions</div></div>
<div style="color:#15CDD2;font-size:30px;font-weight:800;text-align:center">COPY<br><span style="font-size:70px">→</span></div>
<div class="card" style="flex:1;padding:34px 30px;border:4px solid #15CDD2"><div class="lab2" style="color:#0A8F94">January</div><div style="font-size:36px;font-weight:800">Grade 8 Science</div><div style="margin-top:18px;font-size:26px;color:#4A6178;font-weight:600">New join code. No students or scores yet.</div></div></div>'''
A.append(cover('p09-01', P, PL, PC, 'Page One · January set-up', 'Set up January without <span class="strike" style="color:#8EA2B5">rebuilding</span> a <em>thing.</em>',
               None, setup_panel, 470, swipe(1, N), dark=False))
A.append(slide('p09-02', P, PL, PC, 2, N, 'Step 1 · Copy class', 'Copy last term\'s <em>class.</em>',
    steps(['Pick a new or existing class.', 'Choose under <b>"What to copy"</b>.', 'Check the <b>"This will create"</b> panel.', 'Confirm.'])))
A.append(f'''<div class="ab" id="p09-03">{top(P,PL,PC)}<div class="headc"><div class="kick">Step 2 · Start clean</div><h2 class="h2">Students and scores never <em>copy.</em></h2></div>
<div class="panel" style="top:470px;bottom:170px;height:auto"><div class="cols2" style="position:absolute;inset:0;z-index:1">
<div class="c"><h4 style="color:#0A8F94">Copies</h4><div class="li2"><span class="ok"></span>What you tick under "What to copy"</div><div class="li2" style="margin-top:30px;color:#4A6178;font-size:26px">The new class gets its own join code.</div></div>
<div class="c"><h4 style="color:#4A6178">Never copies</h4><div class="li2"><span class="no"></span>Students</div><div class="li2"><span class="no"></span>Their work</div><div class="li2"><span class="no"></span>Sessions</div><div class="li2"><span class="no"></span>Scores</div></div></div></div>
{foot(right=swipe(3,N))}</div>
''')
A.append(slide('p09-04', P, PL, PC, 4, N, 'Step 3 · Hidden until shared', 'Nothing shows to students until you <em>share.</em>',
    '<div class="body">Students see nothing in the new class until you share it, unless you tick <b>"Also copy what is shared with students"</b>.</div>'))
A.append(slide('p09-05', P, PL, PC, 5, N, 'Step 4 · Students in', 'Join code or class <em>list.</em>',
    steps(['<b>Join code:</b> students use Join a Class with your class join code.', '<b>Import List:</b> fill in the .xlsx template, up to 100 students at a time.'])))
A.append(slide('p09-06', P, PL, PC, 6, N, 'Step 5 · First section', 'Share your first <em>page.</em>',
    steps(['Drop the PDF in the section\'s <b>Examples</b> tab.', 'Press <b>Share with Students</b>.'])))
A.append(slide('p09-07', P, PL, PC, 7, N, 'Honest notes', 'Two things to <em>know.</em>',
    steps(['There\'s no year-rollover button, so you copy class by class.', 'Classes, rosters and Copy class work on every plan, including the free Teacher Basic (5 topics per class).'])))
A.append(f'''<div class="ab dark" id="p09-08">{top(P,PL,PC)}
<div class="head" style="top:330px"><div class="kick">Page One</div><h1>Start January on page <em>one.</em></h1><div class="sub">Free for teachers to start. Students never need to pay.</div></div>
<div class="panel" style="height:300px;{DARKPANEL}"><div class="in"><div class="card" style="padding:30px 44px;font-size:40px;font-weight:800">classkite.com</div></div></div>
{foot(right=f'<div class="n2">8/{N}</div>')}</div>
''')

# ---------- p.10 crowdsource ----------
A.append(f'''<div class="ab" id="p10">{top(10,'Common Room','poll')}
<div class="head"><div class="kick">Crowdsourced</div><h1>What's the first thing you do in the first lesson <em>back?</em></h1></div>
<div class="panel" style="height:600px"><div class="ruled" style="z-index:1">
<div class="ln" style="font-size:30px;color:#4A6178;letter-spacing:3px;text-transform:uppercase">First lesson back</div>
<div class="ln"><span class="num">1</span></div><div class="ln"><span class="num">2</span></div><div class="ln"><span class="num">3</span></div>
<div class="ln" style="font-size:26px;color:#4A6178">Best answers feature on page fourteen, with permission.</div></div></div>
{foot(right=chip('Reply in <b>one line</b>'))}</div>
''')

# ---------- p.11 fallback: interleaving carousel (5) ----------
P, PL, PC, N = 11, 'Staffroom Science', 'insight', 5
row = lambda seq: ''.join(f'<span class="blk" style="background:{ {"A":"#0067F8","B":"#05A1D7","C":"#15CDD2"}[x] }">{x}</span>' for x in seq)
mix_panel = f'''<div class="in" style="flex-direction:column;align-items:flex-start;gap:20px;padding:46px 56px">
<div style="color:#BAF0F2;font-size:24px;font-weight:800;letter-spacing:3px">BLOCKED</div><div>{row("AAAABBBBCCCC")[:]}</div>
<div style="color:#BAF0F2;font-size:24px;font-weight:800;letter-spacing:3px;margin-top:10px">MIXED</div><div>{row("ACBABCCABCBA")}</div></div>'''
A.append(cover('p11-01', P, PL, PC, 'Page One · Research for January', 'Mixed practice feels worse and works <em>better.</em>', None, mix_panel, 470, swipe(1, N), dark=False))
A.append(slide('p11-02', P, PL, PC, 2, N, 'The study', 'Shuffled practice won a week <em>later.</em>',
    '<div class="body">College students practised several kinds of maths problem, either one kind at a time or shuffled together. A week later, the shuffled group did <b>far better</b> on the test.</div>',
    src='Rohrer &amp; Taylor (2007), Instructional Science'))
A.append(slide('p11-03', P, PL, PC, 3, N, 'Why it feels worse', 'Mixing makes students choose the <em>method.</em>',
    '<div class="body">Every problem asks: which approach fits this one? Practice feels harder, and that\'s the point.</div>'))
A.append(slide('p11-04', P, PL, PC, 4, N, 'Try it in January', 'One review set. Three topics, <em>mixed.</em>',
    steps(['Pick three topics from last term.', 'Put their questions in one review set.', 'Students revise them together, not one by one.'])))
A.append(slide('p11-05', P, PL, PC, 5, N, 'In ClassKite', 'Bundle practices into one <em>set.</em>',
    steps(['Choose <b>Open several as one self-practice</b>.', 'Tick the practices and name the set.', 'Students revise it from their dashboard.']) + '<div class="srcline"><b>Honest note</b>The study used college students, so treat it as an idea to test with your class.</div>',
    right=chip('Self-practice: <b>free on every plan</b>')))

# ---------- p.12 resolutions carousel (6) ----------
P, PL, PC, N = 12, 'Inside ClassKite', 'trust', 6
refs = [
 ('Rank students against each <em>other.</em>', 'There is no class rank. Students see their own results.', 'classkite.com/features/gradebook'),
 ('Let AI mark or assign <em>work.</em>', 'Marking is deterministic. The AI never assigns anything, and every AI draft is reviewed by the teacher.', 'classkite.com/features/ai-tools-for-teachers'),
 ('Call a quiz flag proof of <em>cheating.</em>', '"A flag is a conversation, not a verdict."', 'classkite.com/features/quiz-conditions'),
 ('Sell personal data or show <em>ads.</em>', 'No selling of personal information, and no third-party ads.', 'classkite.com/trust'),
 ('Charge <em>students.</em>', 'Students never pay. Plans cover teachers only.', 'classkite.com/pricing'),
]
short = ['Rank students against each other', 'Let AI mark or assign work', 'Call a flag proof of cheating', 'Sell data or show ads', 'Charge students']
rl = ''.join(f'<div class="res"><div class="n">{k+1}</div><span class="x">{t}</span></div>' for k, t in enumerate(short))
A.append(cover('p12-01', P, PL, PC, 'Our 2027 resolutions', 'Five things we\'ll keep refusing to <em>do.</em>', None,
               f'<div class="in" style="display:block;padding:40px 48px">{rl}</div>', 580, swipe(1, N), dark=False))
for k, (h, b, s) in enumerate(refs):
    A.append(slide(f'p12-{k+2:02d}', P, PL, PC, k+2, N, f'We won\'t · {k+1} of 5', h,
        f'<div class="body">{b}</div><div class="srcline"><b>On the site</b>{s}</div>'))

html = head + CSS + '\n'.join(A) + '</body></html>'
open(out, 'w').write(html)
print('artboards:', html.count('class="ab'))
