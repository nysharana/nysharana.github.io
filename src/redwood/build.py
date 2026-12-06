"""Builds the Redwood EduTours case study into index.html.

Edit the words and sections in this file (look for SECS = [ near the middle),
the diagrams in pieces2.py / viz3.py, and the styles in /css/redwood.css.
Then run from the repo root:   python3 src/redwood/build.py
It rewrites only the part of index.html between REDWOOD START and REDWOOD END.
"""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = OUT = os.path.join(ROOT, 'index.html')
s = open(SRC).read()
J = json.dumps
R = 'img/rw/'

def phone(img, alt, cls=''):
    return f'<div class="rw-ph {cls}"><div class="rw-scr"><img src="{R}{img}.webp" alt="{alt}" loading="lazy"></div></div>'

def step(img, alt, cap, note=''):
    n = f'<span class="rw-hand">{note}</span>' if note else ''
    return f'<figure class="rw-step">{phone(img, alt)}<figcaption><b>{cap}</b>{n}</figcaption></figure>'

laptop = (f'<div class="rw-lap"><div class="rw-lap-scr"><img src="{R}web-1.webp" alt="The Redwood website: plans, how a simulation works, and checkout." loading="lazy"></div>'
          '<div class="rw-lap-base"></div></div>')

def navphone(img, alt, cls, nav):
    return (f'<div class="rw-ph {cls}"><div class="rw-scr rw-nn"><img src="{R}nn-{img}.webp" alt="{alt}" loading="lazy">'
            f'<img class="rw-nav" src="{R}nn-nav-{nav}.webp" alt="" aria-hidden="true"></div></div>')

cyc = ['brief','s-feel','s-visual','s-headline','s-twist','s-review','s-reflect','shadow','ticket']
hero = ('<div class="rw-stage rw-hero"><span class="rw-hl" aria-hidden="true">Try before<br>you decide.</span>'
        + navphone('worlds', 'Explore worlds: advertising, design, business and more.', 'rw-h1', 'worlds')
        + '<div class="rw-ph rw-hc"><div class="rw-scr rw-cyc rw-nn">' + ''.join(f'<img src="{R}nn-{c}.webp" alt="" style="--i:{i}" loading="eager">' for i, c in enumerate(cyc)) + f'<img class="rw-nav" src="{R}nn-nav-worlds.webp" alt="" aria-hidden="true"></div></div>'
        + navphone('home', 'The Redwood app home screen.', 'rw-h2', 'home')
        + '<span class="rw-hn" aria-hidden="true">one simulation, start to finish ↓</span></div>')

arrow = '<svg class="rw-arr" viewBox="0 0 60 24" aria-hidden="true"><path d="M2 14 C 18 4, 36 4, 54 12 M46 5 L55 12 L46 19"/></svg>'

journey = ('<div class="rw-jr">'
  '<div class="rw-jrow"><span class="rw-jl">Today</span><ol><li>Results</li><li>Asks around</li><li>Watches videos</li><li>Picks a stream</li><li class="rw-bad">“Is this really for me?”</li></ol></div>'
  '<div class="rw-jrow"><span class="rw-jl">With Redwood</span><ol><li>Notices</li><li>Tries it</li><li>Reflects</li><li>Shadows a pro</li><li class="rw-good">“I know why I’m choosing.”</li></ol></div>'
  '</div>')

model = ('<ol class="rw-model">'
  '<li><span>01</span><b>Try</b><p>A one-hour simulation on your phone.</p></li>'
  '<li><span>02</span><b>Reflect</b><p>What you enjoyed, and what you didn’t.</p></li>'
  '<li><span>03</span><b>Shadow</b><p>A day in a real studio with a Guide.</p></li>'
  '</ol>')

flow = ('<div class="rw-stage rw-flow">'
  '<figure class="rw-fl-lap">' + laptop + '<figcaption><b>The website</b><span class="rw-hand">for parents: plans, UPI, done.</span></figcaption></figure>'
  '<div class="rw-code"><span class="rw-hand">access code</span><b>RW7K-4P29</b>' + arrow + '</div>'
  '<figure class="rw-step">' + phone('ob-5', 'The app welcome screen after logging in.') + '<figcaption><b>The app</b><span class="rw-hand">for students: log in, explore.</span></figcaption></figure>'
  '</div>')

sim = ('<div class="rw-stage rw-row">'
  + step('brief', 'The brief: make an ad for a new café near your school.', '1 · The brief', 'a café near your school') + arrow
  + step('s-feel', 'Choosing how the ad should feel.', '2 · Make the calls', 'tone, hook, visual') + arrow
  + step('s-twist', 'The client just changed the brief.', '3 · The twist', 'the client pushes back') + arrow
  + step('s-review', 'Your ad, as a real sponsored post.', '4 · The result', 'your ad, in the feed')
  + '</div>')

real = ('<div class="rw-stage rw-row">'
  + step('s-reflect', 'You created an ad: what you explored and kept changing.', 'Reflect', 'no scores, no verdicts') + arrow
  + step('shadow', 'Ready to shadow: meet Priya, an Executive Creative Director.', 'Meet a Guide', 'a real person, named') + arrow
  + step('ticket', 'You are all set: a booking for a day at an ad studio.', 'Book the day', 'parents can see it all')
  + '</div>')


def mini(img, alt):
    return f'<div class="rw-ph rw-mini"><div class="rw-scr"><img src="{R}{img}.webp" alt="{alt}" loading="lazy"></div></div>'

def track(cls, lab, title, sub, items):
    cells = ''.join(f'<figure class="rw-t-step">{mini(i, a)}<figcaption>{c}</figcaption></figure>' for i, a, c in items)
    return f'<div class="rw-track {cls}"><div class="rw-t-head"><span>{lab}</span><b>{title}</b><em>{sub}</em></div><div class="rw-t-row">{cells}</div></div>'

two = ('<div class="rw-two">'
  + track('rw-t10', 'Class 10', 'A café ad', 'a taste of the job, about an hour',
          [('brief', 'Make an ad for a café near your school.', 'The brief'), ('s-twist', 'The client changes the brief.', 'The twist'), ('s-review', 'Your ad in the feed.', 'Your ad')])
  + track('rw-t12', 'Class 12', 'A real campaign', 'a brand, a budget and a crisis',
          [('c12-1', 'Your first client: a reusable bottle brand.', 'The client'), ('c12-4', 'Split the media budget.', 'The budget'), ('c12-6', 'The campaign launches tomorrow. One thing isn’t ready.', 'The crisis')])
  + '</div>')

cards = ('<figure class="rw-cards"><img src="' + R + 'cards-three.webp" alt="Three Exploration Cards: Challenger, Conversation and Reflection." loading="lazy"></figure>'
  '<ol class="rw-model rw-cardsl">'
  '<li><span>Challenger</span><b>Do it</b><p>A real task, against the clock.</p></li>'
  '<li><span>Conversation</span><b>Ask it</b><p>Questions for the people around you.</p></li>'
  '<li><span>Reflection</span><b>Feel it</b><p>Would you still do this? Take it home.</p></li>'
  '</ol>'
  '<figure class="k-fx k-full"><img src="' + R + 'guide-2.webp" alt="A Guide hands a student an Exploration Card at the studio." loading="lazy"><figcaption>The Guide hands them over on the day.</figcaption></figure>')

campaign = ('<div class="k-two rw-camp"><figure class="k-fx"><img src="' + R + 'billboard-city.webp" alt="Billboard: Don’t just choose your future. Experience it." loading="lazy"><figcaption>The billboard asks the question.</figcaption></figure>'
            '<figure class="k-fx"><img src="' + R + 'tryit-photo.webp" alt="The Try-It Station on a college campus." loading="lazy"><figcaption>The Try-It Station lets you answer it, on campus.</figcaption></figure></div>')

exec(open(os.path.join(HERE, 'pieces2.py')).read())
def SEC(lab, h, p, raw, take=False):
    t = ', take:true' if take else ''
    r = (', raw:' + J(raw)) if raw else ''
    return '{lab:' + J(lab) + t + ', h:' + J(h) + ', p:[' + J(p) + ']' + r + '}'
problem_raw = '<div class="k-research"><div><b>15/15</b><p>students I interviewed wished they’d had hands-on exposure before choosing.</p><a>My interviews · Mumbai, Pune, Aurangabad</a></div><div><b>93%</b><p>of Indian students know of only seven careers, out of 250+.</p><a href="https://www.tribuneindia.com/news/archive/nation/most-indian-students-aware-of-just-seven-career-options-says-study-723306" target="_blank" rel="noopener">Mindler survey of 10,000+ students, 2019</a></div></div>'
exec(open(os.path.join(HERE, 'viz3.py')).read())
def SEC(lab, h, p, raw, take=False):
    t = ', take:true' if take else ''
    r = (', raw:' + J(raw)) if raw else ''
    pp = ('[' + J(p) + ']') if p else '[]'
    return '{lab:' + J(lab) + t + ', h:' + J(h) + ', p:' + pp + r + '}'
idea4 = ('<div class="rw-stage rw-row">'
  + step('class', 'Which journey are you on? Class 10 or Class 12.', 'Pick a world', 'Class 10 or 12') + arrow
  + step('brief', 'Make an ad for a new café near your school.', 'Do the real job', 'about an hour') + arrow
  + step('shadow', 'Ready to shadow: meet a real creative director.', 'Meet the real thing', 'a day in a studio')
  + '</div>')
one12 = '<div class="rw-two rw-one">' + track('rw-t12', 'Class 12', 'A real campaign', 'a brand, a budget and a crisis',
          [('c12-1', 'Your first client: a reusable bottle brand.', 'The client'), ('c12-4', 'Split the media budget.', 'The budget'), ('c12-6', 'The campaign launches tomorrow. One thing isn’t ready.', 'The crisis')]) + '</div>'
def cimg(n, alt):
    return f'<figure class="rw-cf"><img src="{R}{n}.webp" alt="{alt}" loading="lazy"></figure>'
campaign = ('<div class="rw-camp2">'
  + '<div class="rw-cr rw-cr1">' + cimg('camp-marine', 'Billboard on Marine Drive: You know the job title. But do you know the job?') + '</div>'
  + '<div class="rw-cr rw-cr2">' + cimg('camp-experience', 'Billboard: Don’t just choose your future. Experience it.') + cimg('camp-tryit', 'The Try-It Station on a college campus.') + '</div>'
  + '<div class="rw-cr rw-cr3">' + cimg('camp-testdrive', 'Billboard: Your future could use a test drive.') + cimg('camp-ig', 'Instagram carousel: What if you could experience a career before choosing it?') + '</div>'
  + '</div>')
proto_vid = ('<figure class="rw-vid"><video src="' + R + 'redwood-prototype.mp4" poster="' + R + 'redwood-prototype-poster.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Prototype walkthrough: from the home screen, through one advertising simulation, to booking a day in a real studio."></video></figure>')
SECS = [
  SEC('Prototype', 'One simulation, ==start to finish.==', '', proto_vid),
  SEC('Research', 'Big decision. ==Zero experience.==', '', problem_viz),
  SEC('Design', 'So: try it ==before choosing it.==', '', idea4),
  SEC('Research', 'What ==15 students== told me.', '', research_viz),
  SEC('Design', 'A real job, ==in an hour.==', 'One decision per screen.', decisions + '<p class="rw-sub">Then the client changes the brief</p>' + twist),
  SEC('Research', 'Confidence drops ==after choosing.==', '', journey3),
  SEC('Design', '“Not for me” ==is a result too.==', '', reflect_ann),
  SEC('Research', 'Two users. ==One buyer.==', '', personas3),
  SEC('Design', 'Explain first. ==Sell second.==', 'Scroll through the website.', web_scroll + '<p class="rw-sub">Checkout in three steps</p>' + web_flow),
  SEC('User Flow', 'Everything, ==end to end.==', '', flow),
  SEC('Design', 'Class 12 ==goes deeper.==', '', one12),
  SEC('Off the Screen', 'Three cards. ==One real day.==', 'On a Shadow day, cards turn watching into doing.', '<div class="rw-cards2"><figure class="rw-cards rw-c3">' + ''.join(f'<img src="{R}{n}.webp" alt="{a}" loading="lazy">' for n, a in [('card-budget', 'Challenger card: Half the budget.'), ('card-credit', 'Conversation card: Who gets the credit?'), ('card-reflect', 'Reflection card: Would you still do it?')]) + '</figure>' + '<div class="rw-cr rw-crc">' + cimg('cards-studio', 'A guide hands a student a Conversation card: Who gets the credit?') + cimg('cards-budget', 'A student reads a Challenger card: Half the budget.') + '</div></div>'),
  SEC('Campaign', 'One question, ==everywhere.==', 'Billboards, a campus booth and Instagram.', campaign),
  SEC('The Aftertaste', 'Not the right career. The confidence of having tried.', 'Every screen had to answer ==two people at once==.', '', True),
]
entry = '    {slug:"redwood",\n' + ',\n'.join('     ' + l for l in [
  'n:' + J('Redwood EduTours'), 'c:"Digital"', 'k:' + J('App & website'), 'ar:"4/3"', 'img:' + J(R + 'cover-rw.webp'), 'tv:"#C4161C"', 'theme:"redwood"',
  'hero:' + J(hero),
  'd:' + J('An app and a website that let students try a career before they choose one.'),
  'tag:' + J('Try before you decide.'),
  'sum:' + J('An app and website that let students ==try a career for an hour== before choosing the stream that shapes the next decade.'),
  'facts:' + J([['Discipline', 'UX/UI and service design'], ['Made', 'App, website, campaign'], ['For', 'Students and their parents'], ['Tools', 'Figma, FigJam']], ensure_ascii=False),
  'glance:' + J([['The problem', 'Students choose a stream with **no first-hand experience** of it.'], ['What I made', 'A **try-before-you-choose** app, website and real-world day.'], ['What stuck', 'It isn’t lack of direction. It’s **lack of exposure**.']], ensure_ascii=False),
  'secs:[\n' + ',\n'.join('      ' + x for x in SECS) + '\n     ]}'
])

START, END = '    /* REDWOOD START */\n', '    /* REDWOOD END */\n'
block = START + entry + ',\n' + END
if START in s:
    a = s.index(START); z = s.index(END, a) + len(END)
    s = s[:a] + block + s[z:]
else:
    old = re.search(r"    // hidden 1 Nov, add back later: \{slug:'redwood'.*\n", s)
    s = s[:old.start()] + block + s[old.end():] if old else s.replace("    /* NEW4 END */\n", "    /* NEW4 END */\n" + block, 1)
link = '<link rel="stylesheet" href="css/redwood.css">'
if 'js/redwood.js' not in s:
    s = s.replace('</body>', '<script src="js/redwood.js" defer></script>\n</body>', 1) if '</body>' in s else s + '\n<script src="js/redwood.js" defer></script>\n'
if link not in s:
    s = s.replace('<title>', link + '\n<title>', 1)
# every image the case study uses must exist
missing = sorted(set(m for m in re.findall(r'img/rw/[\w.-]+', entry) if not os.path.exists(os.path.join(ROOT, m))))
if missing: raise SystemExit('Missing images: ' + ', '.join(missing))
open(OUT, 'w').write(s)
print('Redwood built into index.html')
