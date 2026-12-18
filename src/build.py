"""Build the static portfolio and copy the reviewed CV into the Pages artifact."""
from pathlib import Path
from html import escape as esc
import json, math, shutil

base=Path(__file__).resolve().parent
out=base.parent/'dist'
out.mkdir(exist_ok=True,parents=True)
items=sum([json.loads((base/file).read_text()) for file in ['projects.json','studio.json']],[])
projects={p['id']:p for p in items}
assert len(projects)==len(items)
featured=['lending','monitor','solver','sara']
icons={
'lending':'<path d="m2 11 16-8 16 8-16 8zM2 18l16 8 16-8M2 25l16 8 16-8"/>',
'monitor':'<circle cx="18" cy="18" r="15"/><circle cx="18" cy="18" r="10"/><circle cx="18" cy="18" r="5"/><path d="M18 18 31 5"/>',
'bitmine':'<ellipse cx="18" cy="9" rx="14" ry="6"/><path d="M4 9v17a14 6 0 0 0 28 0V9M4 17.5a14 6 0 0 0 28 0M12 14.4v8M24 22.9v8"/>',
'sara':'<path d="M18 2c0 12 4 16 16 16-12 0-16 4-16 16 0-12-4-16-16-16 12 0 16-4 16-16zM18 2v32M2 18h32"/><circle cx="18" cy="18" r="11"/>',
'solver':'<path d="M2 8h8q6 0 9 10t9 10h6m-6-6 6 6-6 6M2 28h8q6 0 9-10t9-10h6m-6-6 6 6-6 6"/>',
'relayer':'<path d="M1 16 34 3 20 34l-6-12ZM14 22 34 3M2 26l6-3M9 34l4-6"/>',
'maestro':'<path d="M3 15v7M9 7v22M15 10v16M21 2v32M27 10v16M33 14v8"/>',
'kshana':'<circle cx="18" cy="18" r="9"/><path d="M18 2v5m0 22v5M2 18h5m22 0h5M6 6l4 4m16 16 4 4M6 30l4-4m16-16 4-4"/>',
'lyrivo':'<path d="M12 26V9l18-5v18M12 14l18-5"/><ellipse cx="7.5" cy="27" rx="4.5" ry="3.5"/><ellipse cx="25.5" cy="23" rx="4.5" ry="3.5"/>',
'gist':'<rect x="12" y="3" width="12" height="20" rx="6"/><path d="M7 16a11 11 0 0 0 22 0M18 27v6m-6 0h12"/>',
'babel':'<path d="M4 12V4h8m12 0h8v8m0 12v8h-8m-12 0H4v-8M4 18h28M11 10v5m7-5v5m7-5v5M11 21v5m7-5v5m7-5v5"/>'
}
logo='<svg viewBox="0 0 40 32" aria-hidden="true"><path d="M1 12 C9 12 9 1 16 3 S20 22 27 20 S33 10 39 10 M1 20 C9 20 9 9 16 11 S20 30 27 28 S33 18 39 18" fill="none" stroke="currentColor" stroke-width="4.5"/></svg>'
def wave():
    svg='''<svg viewBox="0 0 560 335" preserveAspectRatio="none" aria-hidden="true">
<defs><linearGradient id="thread-fade" gradientUnits="userSpaceOnUse" x1="-10" x2="585">
<stop offset=".10" stop-color="currentColor" stop-opacity=".8"/>
<stop offset=".38" stop-color="var(--strand)"/>
<stop offset=".60" stop-color="var(--strand)"/>
<stop offset=".9" stop-color="currentColor" stop-opacity=".8"/>
</linearGradient></defs>
<g class="traces" fill="none" stroke="currentColor" stroke-width="1.1">'''
    for i in range(68):
        t=i/67
        x=250+120*t
        style='class="thread"' if i==12 else f'opacity="{.28+.7*math.sin(t*math.pi)**.55:.3f}"'
        svg+=f'<path {style} d="M-10 {212+t*18:.2f} C115 {253-t*206:.2f} {x-137:.2f} {5+320*t:.2f} {x:.2f} {43+215*t:.2f} S{x+142:.2f} {360-430*t:.2f} 585 {80+188*t:.2f}"/>'
    svg+='</g><path stroke="currentColor" opacity=".45" d="M93 68h11m-5.5-5.5v11M451 36h11m-5.5-5.5v11M159 277h11m-5.5-5.5v11M465 291h11m-5.5-5.5v11"/></svg>'
    return f'''<div class="wave">
<button class="pluck" type="button" aria-label="Send a ripple through the wave" disabled>{svg}</button>
</div>'''

# Use paths so mobile browsers never replace navigation arrows with emoji.
arrow = '<svg class="arrow" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 10h16m-7-7 7 7-7 7"/></svg>'
outward = arrow.replace('class="arrow"', 'class="arrow outward"')
backward = arrow.replace('class="arrow"', 'class="arrow backward"')

def url(p):
    return p['group']+'/'+p['id']+'/'
def rows(ids):
    result=''
    for i,key in enumerate(ids,1):
        p=projects[key]
        result+=f"""<a class="row" href="@/{url(p)}index.html"><span class="mono">{i:02}</span>
<svg viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="1.55" aria-hidden="true">{icons[key]}</svg>
<strong>{esc(p['name'])}</strong><small>{esc(p['summary'])}</small>{outward}</a>"""
    return result
def chapter(title,*paragraphs):
    return '<section class="chapter"><h2>'+esc(title)+'</h2><div class="copy">'+''.join('<p>'+esc(p)+'</p>' for p in paragraphs)+'</div></section>'
def mast(label,title,sub):
    return f'<div class="mast"><div class="eyebrow">{esc(label)}</div><h1>{esc(title)}<span>.</span></h1><p>{esc(sub)}</p></div>'
def bar(title,link=''):
    return f'<div class="bar"><span>{title}</span>{link}</div>'
def links(pairs):
    return '<div class="links">'+''.join(f'<a href="{esc(href)}">{esc(name)} {outward}</a>' for name,href in pairs)+'</div>' if pairs else ''
def article(p,nxt):
    dest=p['group']
    impact=''.join(f'<li><strong>{esc(title)}</strong> {esc(detail)}</li>' for title,detail in p['impact'])
    return f"""<article class="story">
<a class="back" href="@/{dest}/index.html">{backward} Back to {dest}</a>
<h1>{esc(p['name'])}</h1>
<div class="meta">{''.join('<span>'+esc(label)+'</span>' for label in p['context'])}</div>
<p>{esc(p['intro'])}</p>
<ul class="impact">{impact}</ul>
{links(p['links'])}
</article>
<div class="end"><a href="@/work/index.html">All projects</a><a href="@/{url(nxt)}index.html">Next · {esc(nxt['name'])} {arrow}</a></div>"""
def index(group):
    ids=[p['id'] for p in items if p['group']==group]
    return bar('Engineering' if group=='work' else 'Studio &amp; independent projects',f'<span>{len(ids):02}</span>')+rows(ids)
pages={}
pages['']=('Nami Shah · Development Manager & founder','''<section class="hero"><div class="intro"><div class="eyebrow">9+ years in engineering &amp; security</div><h1>Nami Shah<span>.</span></h1>
<p>Development Manager at OpenZeppelin and founder of Third Origin. I went from testing software for security flaws to leading a team that built financial systems.</p></div>'''+wave()+'</section>'+bar('Selected work',f'<a href="@/work/index.html">All projects ({len(items)}) {arrow}</a>')+rows(featured))
pages['work/']=('All projects',mast(f'Work / {len(items)}','Projects','I led the delivery of an institutional lending platform, built the first version of OpenZeppelin Monitor and coordinated engineering work with the Ethereum Foundation on cross-chain settlement.')+index('work')+'<div class="space"></div>'+index('studio'))
pages['studio/']=('Studio',mast('Third Origin & personal projects','Studio','I founded Third Origin to build consumer apps and tools for engineers. My independent projects included SARA, a hackathon winner that Fluidkey adopted for account recovery.')+index('studio')+'<div class="space"></div>'+links([('Visit Third Origin','https://thirdorigin.io/')]))
pages['about/']=('About Nami',
    mast('Dubai, UAE','About me','I started in cybersecurity, testing how software could fail. Later, I built financial systems where a missed transaction or a duplicate payment could change someone’s balance.')
    +chapter('Engineering leadership',
        'I joined OpenZeppelin, now part of S&P Global Ratings, as a Full Stack Ethereum Developer in 2021. I earned three promotions in four years, becoming Development Manager in July 2025.',
        'I led a team of up to three engineers across client projects. I led client calls, wrote technical designs, estimated delivery timelines and advised on staffing.')
    +chapter('Independent work',
        'I co-founded App Maven, a two-person UK software consultancy. I led web and mobile projects for startups and managed client relationships and finances.',
        'I founded Third Origin as a solo studio for products I built in my own time. In January 2026, I switched to contracting with OpenZeppelin through the studio, with no change to my role.')
    +links([('cv@nami.sh','mailto:cv@nami.sh'),('GitHub','https://github.com/shahnami'),('LinkedIn','https://linkedin.com/in/namis'),('CV (PDF)','https://cv.nami.sh/')]))
for i,p in enumerate(items):
    pages[url(p)]=(p['name'],article(p,items[(i+1)%len(items)]))
def header(route):
    s=f'<nav class="nav" aria-label="Main"><a class="brand" href="@/index.html">{logo}nami.sh</a>'
    for tab in ['work','studio','about']:
        current=' aria-current="page"' if route.startswith(tab+'/') else ''
        s+=f'<a href="@/{tab}/index.html"{current}>{tab.title()}</a>'
    return s+f'<a class="optional" href="mailto:cv@nami.sh">Contact</a><a class="cv" href="https://cv.nami.sh/">CV <span class="optional">PDF</span> {outward}</a></nav>'
footer=f'<footer><span>Dubai, UAE</span><a href="mailto:cv@nami.sh">cv@nami.sh {outward}</a><a href="https://github.com/shahnami">GitHub {outward}</a><a href="https://linkedin.com/in/namis">LinkedIn {outward}</a></footer>'
for route,(title,body) in pages.items():
    output=out/route/'index.html'
    output.parent.mkdir(exist_ok=True,parents=True)
    template=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | nami.sh</title>
<link rel="icon" href="@/favicon.ico?v=2" sizes="16x16 32x32 48x48">
<link rel="icon" href="@/favicon.svg?v=2" type="image/svg+xml" sizes="any">
<link rel="canonical" href="https://nami.sh/{route}"><link rel="stylesheet" href="@/site.css"><script src="@/site.js" defer></script></head>
<body><div class="ns"><div class="wrap">{header(route)}<main>{body}</main>{footer}</div></div></body></html>'''
    output.write_text(template.replace('@/', '/').replace('/index.html"', '/"'))
for file in ['site.css','site.js']:
    shutil.copyfile(base/file,out/file)
shutil.copytree(base.parent/'public',out,dirs_exist_ok=True)
# Older CV bookmarks should always lead to the same reviewed document.
for alias in ['cv/index.html', 'cv.html']:
    target=out/alias
    target.parent.mkdir(exist_ok=True)
    target.write_text("""<!doctype html><html lang="en"><meta charset="utf-8">
<title>Nami Shah | CV</title><meta http-equiv="refresh" content="0;url=/nami-shah-cv.pdf">
<a href="/nami-shah-cv.pdf">Open Nami Shah’s CV (PDF)</a></html>""")
print('Generated',len(pages),'pages in',out)
