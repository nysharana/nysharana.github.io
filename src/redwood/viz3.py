# lighter data pieces for v7
def dots(n, tot, cls=''):
    return f'<span class="dr-dots {cls}">' + ''.join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(tot)) + '</span>'

problem_viz = ('<div class="pv">'
  '<figure class="pv-c"><figcaption><b>7</b><span>careers the average Indian student knows, out of 250+</span></figcaption>'
  + dots(7, 250, 'pv-grid') +
  '<a class="pv-src" href="https://www.tribuneindia.com/news/archive/nation/most-indian-students-aware-of-just-seven-career-options-says-study-723306" target="_blank" rel="noopener">Mindler, 10,000+ students</a></figure>'
  '<figure class="pv-c"><figcaption><b>15/15</b><span>students I interviewed wished they’d tried it first</span></figcaption>'
  + dots(15, 15, 'pv-ppl') +
  '<span class="pv-src">My interviews · Mumbai, Pune, Aurangabad</span></figure>'
  '</div>')

rows = [('Wanted to try it first', 15), ('Family and friends steered', 13), ('Curious, but no access', 10),
        ('Ruling out felt like progress', 8), ('Switched after struggling', 5)]
research_viz = ('<div class="dr"><span class="dr-h">What I kept hearing <em>· out of 15</em></span>'
  + ''.join(f'<div class="dr-r"><span class="dr-l">{l}</span>{dots(n, 15)}<b>{n}</b></div>' for l, n in rows)
  + '<p class="dr-q">“Reading never showed me a normal day.”<small>Student, 17</small></p></div>')

def pc(no, name, meta, quote, dark=False):
    return f'<div class="pz pz2{" pz-d" if dark else ""}"><span class="pz-no">{no}</span><b>{name}</b><span class="pz-m">{meta}</span><q>{quote}</q></div>'
personas3 = ('<div class="pzs">'
  + pc('User', 'Aryan, 16', 'Class 10 · Mumbai', 'I just want to know what I’m getting into.')
  + pc('User', 'Diya, 17', 'Class 12 · Pune', 'There are so many things I’d like to try.')
  + pc('Buyer', 'Mr Kapoor', 'Parent', 'I need to know they’re safe.', True) + '</div>')

pts = [(100, 40), (300, 92), (500, 70), (700, 150), (900, 196)]
feel = ['hopeful', 'confused', 'curious', 'unsure', 'stuck']
jstages = [('Results day', 'marks decide'), ('Asks around', 'advice, not experience'), ('Looks online', 'information, no feel'),
           ('Picks a stream', 'no way to test it'), ('First months', 'switching costs a year')]
_d = 'M100 40 C200 40 220 92 300 92 S420 70 500 70 S620 150 700 150 S840 196 900 196'
journey3 = ('<div class="jc"><span class="jc-k">How sure students feel <em>· from results day to the first months in a stream</em></span>'
  '<div class="jc-p"><span class="jc-ax"><b>↑ sure</b><b>unsure ↓</b></span><svg viewBox="0 0 1000 230" preserveAspectRatio="none" aria-label="Students feel less and less sure at each stage, and least sure in the first months of the new stream.">'
  '<defs><linearGradient id="jcg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#A9D3F2" stop-opacity=".7"/><stop offset="1" stop-color="#A9D3F2" stop-opacity="0"/></linearGradient></defs>'
  f'<path class="jc-a" d="{_d} V230 H100Z"/><path class="jc-l" pathLength="1" d="{_d}"/></svg>'
  + ''.join(f'<i class="jc-dot{" e" if k == 4 else ""}" style="left:{x/10}%;top:{y/230*100:.1f}%"><span>{feel[k]}</span></i>' for k, (x, y) in enumerate(pts))
  + '</div><ol class="jc-s">' + ''.join(f'<li><b>{s}</b><span>{p}</span></li>' for s, p in jstages) + '</ol></div>')
