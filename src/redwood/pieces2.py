"""New Redwood case-study pieces: FigJam-style boards + annotated devices."""
R = 'img/rw/'

def fj(tag, inner, cls=''):
    return f'<div class="fj {cls}"><span class="fj-tag"><i></i>{tag}</span>{inner}</div>'

def st(text, c='y', who=''):
    w = f'<small>{who}</small>' if who else ''
    return f'<div class="st st-{c}"><p>{text}</p>{w}</div>'

ARR = '<svg class="fj-arr" viewBox="0 0 48 16" aria-hidden="true"><path d="M2 8H44M37 2L45 8L37 14"/></svg>'

# ---------- affinity map ----------
clusters = [
    ('15/15', 'Wanted to try first', 'y', ['“Wished I’d seen the work up close.”', '“Reading never showed a normal day.”']),
    ('13/15', 'Family & friends steer', 'p', ['“Parents’ advice came first.”', '“I picked what my friends picked.”']),
    ('10/15', 'Curious, no access', 'b', ['“No one to show me.”', '“Workshops felt costly or far.”']),
    ('8/15', 'Ruling out is clarity', 'g', ['“Disliking it was useful.”', '“Knowing what I don’t want is progress.”']),
    ('5/15', 'Switched after struggling', 'v', ['“Changed course a year in.”', '“Felt like time was lost.”']),
]
aff = fj('FigJam · Affinity map, 15 interviews', '<div class="aff">' + ''.join(
    f'<section class="fj-sec"><header><b>{t}</b><span>{n}</span></header>' + ''.join(st(q, c) for q in qs) + '</section>'
    for n, t, c, qs in clusters) + '</div>')

# ---------- see vs true ----------
seetrue = fj('FigJam · What we see vs what’s true', '<div class="svt">'
    '<section class="fj-sec"><header><b>What we see</b></header>' + st('Marks and family decide the stream.', 'p') + st('Online research explains a career.', 'p') + '</section>'
    + ARR +
    '<section class="fj-sec"><header><b>What’s actually true</b></header>' + st('Many already know what they want.', 'g') + st('They’ve just never felt what it’s like.', 'g') + '</section>'
    + ARR +
    '<div class="svt-out"><span>Insight</span>It isn’t lack of direction. It’s <em>lack of exposure.</em></div>'
    '</div>')

# ---------- personas ----------
def persona(no, name, meta, quote, need, dark=False):
    return (f'<div class="pz{" pz-d" if dark else ""}"><span class="pz-no">{no}</span><b>{name}</b><span class="pz-m">{meta}</span>'
            f'<q>{quote}</q><span class="pz-n"><i>Needs</i>{need}</span></div>')
personas = ('<div class="pzs">'
    + persona('User · 01', 'Aryan, 16', 'Class 10 · Mumbai', 'I already know what I want. I just want to know what I’m getting into.', 'A quick, low-risk way to test his choice')
    + persona('User · 02', 'Diya, 17', 'Class 12 · Pune', 'There are so many things I’d like to try.', 'Many small tries she can compare')
    + persona('Buyer · 03', 'Mr Kapoor', 'Parent', 'I want my child to explore, but I need to know they’re safe.', 'Clear structure, safety, honest pricing', True)
    + '</div>')

# ---------- journey today ----------
stages = [('Results are out', '“What will my marks allow?”', 'Marks decide before interest'),
          ('Asks around', '“Everyone says something different.”', 'Advice, not experience'),
          ('Looks online', '“But what is it actually like?”', 'Information, no feel'),
          ('Picks a stream', '“Safer to pick the usual.”', 'No way to test it first'),
          ('First months in', '“Is this really for me?”', 'Switching costs a year')]
jm = fj('FigJam · Journey map, today', '<div class="jm2">'
    '<span class="jm2-l">Stage</span>' + ''.join(f'<div class="jm2-s"><i>{i+1}</i>{s}</div>' for i, (s, _, _) in enumerate(stages)) +
    '<span class="jm2-l">Thinking</span>' + ''.join(st(t, 'y') for _, t, _ in stages) +
    '<span class="jm2-l">Pain</span>' + ''.join(st(p, 'p') for _, _, p in stages) +
    '<span class="jm2-l">Feeling</span><svg class="jm2-c" viewBox="0 0 1000 110" preserveAspectRatio="none" aria-label="Confidence drops at every stage">'
    '<path d="M100 22 C 200 30, 250 50, 300 50 S 440 30, 500 36 S 640 66, 700 78 S 850 96, 900 100"/>'
    '<circle cx="100" cy="22" r="8"/><circle cx="300" cy="50" r="8"/><circle cx="500" cy="36" r="8"/><circle cx="700" cy="78" r="8"/><circle class="e" cx="900" cy="100" r="8"/></svg>'
    '</div>')

# ---------- HMW + model ----------
hmw = ('<div class="hmw2">' + st('How might we make <b>first-hand experience</b> feel <b>trustworthy and accessible</b> for 16-year-olds, and their parents?', 'y') +
       '<span class="rw-hand hmw-n">← the question every screen answers</span></div>')

# ---------- user flow (flowchart) ----------
def nd(t, k='p'):
    return f'<span class="fc fc-{k}">{t}</span>'
def dec(t):
    return f'<span class="fc fc-d"><span>{t}</span></span>'
def br(a, b, la, lb):
    return f'<span class="fc-br"><span><em>{la}</em>{ARR}{a}</span><span><em>{lb}</em>{ARR}{b}</span></span>'
RET = '<svg class="fc-ret" viewBox="0 0 1000 60" preserveAspectRatio="none" aria-hidden="true"><path d="M960 0 V22 Q960 30 952 30 H48 Q40 30 40 38 V56"/><path d="M33 48 L40 58 L47 48"/></svg>'
flow = fj('FigJam · User flow, end to end', '<div class="fc-wrap">'
    '<div class="fc-lane"><span class="fc-ln">Website · parent</span>'
    '<div class="fc-row">' + nd('Sees a billboard or post', 's') + ARR + nd('Lands on the website') + ARR + nd('Reads how it works') + ARR + dec('Who’s paying?') +
    br(nd('Ticks “I’m a parent”'), nd('Pays themselves'), 'parent', 'student') + ARR + nd('Pays with UPI') + ARR + nd('Access code', 'k') + '</div></div>'
    + RET +
    '<div class="fc-lane"><span class="fc-ln">App · student</span>'
    '<div class="fc-row">' + nd('Logs in with number') + ARR + nd('Home') + ARR + nd('Picks a world') + ARR + dec('Class 10 or 12?') +
    br(nd('Café ad, ~1 hr'), nd('Brand campaign'), '10', '12') + ARR + nd('Client changes the brief', 'h') + ARR + nd('Reflects') + '</div></div>'
    + RET +
    '<div class="fc-lane"><span class="fc-ln">Real world</span>'
    '<div class="fc-row">' + dec('Want to go deeper?') +
    br(nd('Books a Shadow day'), nd('Tries another world ↺', 'x'), 'yes', 'not yet') + ARR + nd('Day with a Guide + cards') + ARR + nd('Decides, with reasons', 'e') + '</div></div>'
    '</div>')

# ---------- sitemap ----------
def col(head, items):
    return f'<div class="sm-col"><span class="fc fc-p sm-h">{head}</span>' + ''.join(f'<span class="fc sm-i">{i}</span>' for i in items) + '</div>'
sitemap = fj('FigJam · App map', '<div class="sm">'
    '<span class="fc fc-s sm-root">Redwood app</span><div class="sm-bar"></div><div class="sm-cols">'
    + col('Home', ['Continue simulation', 'Explore routes', 'Your plan'])
    + col('Worlds', ['Browse worlds', 'World page', 'Class 10 / Class 12', 'Simulation · 6 steps', 'Reflection', 'Book a Shadow'])
    + col('Passport', ['A stamp per world', 'Saved reflections', 'Shadow tickets'])
    + col('Profile', ['Access code & plan', 'Parent link'])
    + '</div></div>')

# ---------- annotated devices ----------
def pins(points):
    out = ''
    for i, (y, side, t, sub) in enumerate(points, 1):
        out += (f'<div class="rwan rwan-{"left" if side=="l" else "right"}" style="--y:{y}%"><span class="rwan-t"><b><i>{i}</i>{t}</b>{sub}</span>'
                f'<span class="rwan-l"></span><span class="rwan-d"></span></div>')
    return out

def aphone(img, alt, points, cls=''):
    return (f'<div class="ann {cls}"><div class="ann-dev"><div class="rw-ph"><div class="rw-scr"><img src="{R}{img}.webp" alt="{alt}" loading="lazy"></div></div>'
            + pins(points) + '</div></div>')

def browser(img, alt, cls=''):
    return f'<div class="bw {cls}"><div class="bw-bar"><i></i><i></i><i></i><span></span></div><div class="bw-scr"><img src="{R}{img}.webp" alt="{alt}" loading="lazy"></div></div>'

def alap(img, alt, points):
    return (f'<div class="ann ann-lap"><div class="ann-dev">' + browser(img, alt) + pins(points) + '</div></div>')

web_ann = alap('web-hero2', 'The Redwood website hero: try a world before you choose it.', [
    (30, 'l', 'One clear promise', 'The idea in one line.'),
    (62, 'l', 'Two clear actions', 'Plans, or how it works.'),
    (52, 'r', 'Real worlds, upfront', 'Cards show what to try.')])

web_flow = ('<div class="wf">'
    + ''.join(f'<figure>{browser(i, a)}<figcaption><i>{n}</i>{c}</figcaption></figure>' + (ARR if n < 3 else '')
              for n, (i, a, c) in enumerate([('web-2c', 'Checkout', 'Pick a plan, pay'),
                                              ('web-3c', 'UPI approval', 'Approve on UPI'), ('web-4c', 'Access code', 'Get your code')], 1))
    + '</div>')

home_ann = aphone('home', 'The app home screen.', [
    (16, 'l', 'A personal welcome', 'Your name, one question.'),
    (46, 'l', 'Pick up where you left off', 'Progress on the world you’re in.'),
    (80, 'l', 'See where it could lead', 'Routes link a curiosity to real careers.')])

reflect_ann = aphone('s-reflect', 'Reflection after the simulation.', [
    (44, 'r', 'What you explored', 'Message, visuals, tone.'),
    (62, 'r', 'What you kept changing', 'Where you went back most.'),
    (84, 'r', 'What you noticed', 'In your own words.')], 'ann-r')

budget_ann = aphone('c12-4', 'Class 12: spend a real media budget.', [
    (33, 'l', 'A live ledger', 'Spend and balance update with every choice.'),
    (55, 'l', 'A real dilemma', 'Big experiences reach fewer people.'),
    (82, 'l', 'Pick your channels', 'Toggle each one, stay under the cap.')])

decisions = ('<div class="rw-stage rw-row rw-dec">'
    + ''.join(f'<figure class="rw-step"><div class="rw-ph"><div class="rw-scr"><img src="{R}{i}.webp" alt="{a}" loading="lazy"></div></div><figcaption><b>{c}</b></figcaption></figure>'
              + ('<svg class="rw-arr" viewBox="0 0 60 24" aria-hidden="true"><path d="M2 14 C 18 4, 36 4, 54 12 M46 5 L55 12 L46 19"/></svg>' if k < 4 else '')
              for k, (i, a, c) in enumerate([('s-feel', 'How should your ad feel?', 'Set the tone'), ('s-notice', 'What should people notice?', 'Pick the hook'),
                                              ('s-visual', 'Pick a visual.', 'Choose a visual'), ('s-headline', 'Write your headline.', 'Write the headline')], 1))
    + '</div>')

twist = ('<div class="tw">'
    '<div class="ann-dev">' + '<div class="rw-ph"><div class="rw-scr"><img src="' + R + 's-twist.webp" alt="The client just changed the brief." loading="lazy"></div></div></div>'
    '<div class="tw-mid"><span class="rw-hand">mid-task, the café changes its mind</span><svg class="tw-a" viewBox="0 0 160 40" aria-hidden="true"><path d="M4 30 C 50 2, 110 2, 152 22 M140 12 L153 22 L139 30"/></svg>'
    '<b>Not a quiz.<br>A real job.</b></div>'
    '<div class="ann-dev">' + '<div class="rw-ph"><div class="rw-scr"><img src="' + R + 's-reply.webp" alt="The café owner replies to your ad." loading="lazy"></div></div></div>'
    '</div>')

# Website you can scroll through: the page moves inside the browser, and the markers change at each stop.
WEB_STOPS = [
    (0,    [(30, 'l', 'One clear promise', 'The idea in one line.'), (62, 'l', 'Two clear actions', 'Plans, or how it works.'), (52, 'r', 'Real worlds, upfront', 'Cards show what to try.')]),
    (800,  [(16, 'l', 'Not a test', 'A taste of the real work.'), (48, 'r', 'Four promises', 'Brief, time, reflection, a guide.')]),
    (1460, [(32, 'l', 'The café job', 'Six steps, shown up front.'), (40, 'r', 'The app, on screen', 'Parents see what kids do.'), (63, 'l', '“Not for me” counts', 'Ruling a world out is progress.')]),
    (2230, [(42, 'l', 'Four steps', 'Plan, pay, code, play.'), (60, 'r', 'Parents can pay', 'UPI, card or netbanking.')]),
    (2830, [(56, 'l', 'Three plans', 'Prices upfront, ₹299 to ₹1,799.'), (58, 'r', 'One highlighted', 'The pick for most families.')]),
    (3888, [(14, 'l', 'Questions first', 'Answered before anyone pays.'), (10, 'r', 'Career test? No.', 'Says plainly what it isn’t.'), (88, 'l', 'Ends on the promise', 'Try before you decide.')]),
]
web_scroll = ('<div class="wsc" style="--n:' + str(len(WEB_STOPS)) + '" data-stops="' + ','.join(str(y) for y, _ in WEB_STOPS) + '" data-h="4788">'
    '<div class="wsc-stick"><div class="ann ann-lap"><div class="ann-dev">'
    '<div class="bw"><div class="bw-bar"><i></i><i></i><i></i><span></span></div><div class="bw-scr wsc-scr">'
    f'<img src="{R}web-1.webp" alt="The Redwood website, from the promise at the top to the plans and parent questions at the bottom." loading="eager" decoding="async"></div></div>'
    + ''.join(f'<div class="rwg{" on" if k == 0 else ""}" data-s="{k}">' + pins(pts) + '</div>' for k, (_, pts) in enumerate(WEB_STOPS))
    + '</div></div><ol class="wsc-dots">' + ''.join(f'<li{" class=on" if k == 0 else ""}></li>' for k in range(len(WEB_STOPS))) + '</ol></div></div>')
