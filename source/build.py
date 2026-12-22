# Builds the site: dist/ (one HTML file per page, for hosting) and preview/index.html (all pages in one, for review).
import base64, html, os, re
from pages import PAGES, NAME, title
# Public address of the site, with no slash at the end. Set it before going live: BASE=https://example.com python3 build.py
BASE=os.environ.get('BASE','').rstrip('/')
FONT='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Inter:wght@400;500;600&display=swap">'
css,js=open('site.css').read(),open('site.js').read()
DIM={'AI labs pay for what companies like yours know.':('AI labs pay for',),'AI labs pay for what your job sites taught you.':('AI labs pay for',),'Nothing leaves your systems until you sign.':('Nothing leaves your systems',),"How much is your company's know-how worth to AI?":('How much is',),'Closing your company? What it learned can still pay you.':('Closing your company?',),'See if you qualify</h1>':('See if',),'Your work is the part AI has never seen':('Your work is',),'You stay in control':('You stay',),'What it can pay':('What it',),'Personal details come out first':('Personal details',),'Find your industry':('Find your',)}
def dim(b):
    for k,(d,) in DIM.items():
        b=re.sub(r'(<h[12][^>]*>)'+re.escape(k),lambda m:m[1]+k.replace(d,f'<span class="d">{d}</span>',1),b)
    # Title Case for every header except FAQ questions, which end in a question mark inside h3
    def cap(m):
        if m[2]=='h3' and m[3].endswith('?'): return m[0]
        if '<span' in m[3]:
            x=re.match(r'<span class="d">(.*?)</span>(.*)',m[3]); n=len(x[1]); t=title(x[1]+x[2]); inner=f'<span class="d">{t[:n]}</span>{t[n:]}'
        else: inner=title(m[3])
        return m[1]+inner+f'</{m[2]}>'
    b=re.sub(r'(<(h[123])[^>]*>)(.*?)</\2>',cap,b)
    return re.sub(r'(<figcaption>)([^<]+)(</figcaption>)',lambda m:m[1]+title(m[2])+m[3],b)
NAV=[('how-it-works','How It Works'),('pay','What It Pays'),('protections','Your Protections'),('faq','Questions')]
def head(cur,logo):
    return f'<header><div class="in"><a href="{{{{index}}}}" aria-label="NSBM.ai home"><img src="{logo}" alt="NSBM.ai" width="132" height="24"></a><button class="btn alt" id="menu" type="button" aria-expanded="false">Menu</button><nav aria-label="Main">'+''.join(f'<a href="{{{{{k}}}}}"'+(' aria-current="page"' if k==cur else '')+f'>{t}</a>' for k,t in NAV)+'<a class="btn" href="{{fit-check}}">See if you qualify</a></nav></div></header>'
def foot(logo):
    return f'<footer><div class="in"><div class="ft"><div><img src="{logo}" alt="NSBM.ai" width="132" height="24"><p>{NAME} pays established companies for the know-how in their records. The payment is for licensing a copy of those records to an AI company for training.</p></div><div><h3>Companies</h3><a href="{{{{construction}}}}">Construction</a><a href="{{{{closing}}}}">Closing a Company</a><a href="{{{{fit-check}}}}">Fit Check</a></div><div><h3>NSBM</h3><a href="https://nsbm.ai">NSBM.ai</a><a href="https://nsbm.ai/referrers">For Referrers</a><a href="{{{{faq}}}}">Questions</a></div></div><div class="fb"><span>NSBM.ai is a practice of NSBM Incorporated.</span><a href="https://nsbm.ai/terms">Terms</a><a href="https://nsbm.ai/privacy">Privacy</a><span>hello@nsbm.ai</span></div></div></footer>'
def link(s,f):
    s=re.sub(r'(<h[12]>.*?</h[12]>)',lambda m:re.sub('([Kk]now)-([Hh]ow)','\\1\u2011\\2',m[1]),s)
    return re.sub(r'\{\{([a-z-]+)\}\}(#\w+)?',lambda m:f(m[1]),s)
os.makedirs('dist',exist_ok=True); os.makedirs('preview',exist_ok=True)
import shutil
for o in ('dist','preview'): shutil.copytree('photos',o+'/img',dirs_exist_ok=True)
for f in ('logo.svg','favicon.svg','site.css'): open('dist/'+f,'w').write(open(f).read())
open('dist/site.js','w').write(js.replace('/*ROUTER*/\n',''))
for k,p in PAGES.items():
    t,d=html.escape(title(p['title'])),html.escape(p['desc'])
    h=f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><meta name="description" content="{d}"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><link rel="icon" href="favicon.svg">{FONT}<link rel="stylesheet" href="site.css"></head>\n<body>{head(k,"logo.svg")}<main>{dim(p["body"])}</main>{foot("logo.svg")}<script src="site.js"></script></body></html>'
    if BASE:
        u=BASE+('/' if k=='index' else f'/{k}.html')
        h=h.replace('</title>',f'</title><link rel="canonical" href="{u}"><meta property="og:url" content="{u}"><meta property="og:type" content="website"><meta property="og:image" content="{BASE}/img/share.jpg"><meta name="twitter:card" content="summary_large_image">',1)
    open(f'dist/{k}.html','w').write(link(h,lambda x:f'{x}.html'))
logo='data:image/svg+xml;base64,'+base64.b64encode(open('logo.svg','rb').read()).decode()
router='''const ids=$$('main').map(m=>m.id.slice(2));
let cur=null;const show=to=>{const h=typeof to==='string'?to:location.hash.slice(1);if(h===cur)return;cur=h;const k=ids.includes(h)?h:'index';$$('main').forEach(m=>m.hidden=m.id!=='p-'+k);$$('nav a').forEach(a=>a.hash==='#'+k&&!a.classList.contains('btn')?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));scrollTo(0,0)};
addEventListener('hashchange',show);document.addEventListener('click',e=>{const a=e.target.closest('[data-jump]');if(a){e.preventDefault();$('#'+a.dataset.jump).scrollIntoView();return}const l=e.target.closest('a[href^="#"]');if(l){const h=l.getAttribute('href').slice(1);e.preventDefault();show(h);try{location.hash=h}catch{}}});show();'''
hot=open('hot.txt').read()
mains=''.join(f'<main id="p-{k}"{"" if k=="index" else " hidden"}>{dim(p["body"])}</main>' for k,p in PAGES.items())
pv=f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Know-How Program website</title><meta name="claude:search" content="Website preview for The Know-How Program from NSBM.ai: a homepage, a construction industry page, pay ranges, protections, how it works, questions, a page for closing companies and a five-question fit check. Black and white photos of people at work, with rose accents. Visitors click between pages and test the fit check, which sends nothing.">{FONT}<style>{css}</style></head>\n<body>{head("",logo)}{mains}{foot(logo)}<script>{js.replace("/*ROUTER*/",router).replace("PREVIEW = false","PREVIEW = true")}</script>{hot}</body></html>'
open('preview/index.html','w').write(link(pv,lambda x:'#'+x))
# One self-contained file with the photos inside, for opening straight from a chat or a folder
os.makedirs('single',exist_ok=True)
one=re.sub(r'src="(img/[a-z]+\.jpg)"',lambda m:'src="data:image/jpeg;base64,'+base64.b64encode(open('dist/'+m[1],'rb').read()).decode()+'"',open('preview/index.html').read())
open('single/Know-How-Website.html','w').write(one)
# Page for bad links, plus search engine files once the address is known
open('dist/404.html','w').write(re.sub(r'<main>.*</main>','<main><section class="hero small"><div class="in"><h1>That Page Isn\'t Here</h1><p class="lead">It may have moved.</p><p class="btns"><a class="btn" href="index.html">Go to the homepage</a></p></div></section></main>',re.sub(r'<title>.*?</title>.*?<link rel="icon"','<title>Page Not Found</title><meta name="robots" content="noindex"><link rel="icon"',open('dist/index.html').read(),flags=re.S),flags=re.S))
if BASE:
    open('dist/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
    open('dist/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f"<url><loc>{BASE}/{'' if k=='index' else k+'.html'}</loc></url>" for k in PAGES)+'</urlset>\n')
