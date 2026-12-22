# Page content. {{name}} becomes a link to that page. NAME is the program name: change it once here.
from industries import ALL, BY, GROUPS, TOP
NAME = "The Know-How Program"
SHORT = "Know-How Program"

def pic(name, alt, cls=""):
    return f'<img class="ph {cls}" src="img/{name}.jpg" alt="{alt}" loading="lazy">'

def shot(name, alt, src, text):
    # Hero photo with one made-up message laid over it
    return f'<figure class="shot">{pic(name, alt)}<figcaption><span>{src}</span><p>{text}</p><b>The Know-How</b></figcaption></figure>'

SMALL = set("a an the and or for of in on to at by with from as but".split())
def title(t):
    out, first = [], True
    for w in t.split(" "):
        core = w.lower()
        if w and (first or core not in SMALL):
            w = "-".join(p[:1].upper() + p[1:] for p in w.split("-"))
        out.append(w); first = w.endswith(("?", ".", ":"))
    return " ".join(out)


def cta(h, p, label="See if you qualify", ind=""):
    d = f' data-ind="{ind}"' if ind else ""
    return f'<section class="cta"><div class="in"><h2>{h}</h2><p>{p}</p><p class="btns"><a class="btn" href="{{{{fit-check}}}}"{d}>{label}</a></p></div></section>'

def questions(heading, items, tint=False, more=""):
    # Heading on the left, accordion on the right. The first answer starts open.
    rows = "".join(f'<details{" open" if n == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for n, (q, a) in enumerate(items))
    return f'<section{" class=tint" if tint else ""}><div class="in qa"><div><h2>{heading}</h2>{more}</div><div class="acc">{rows}</div></div></section>'

def side(heading, img, alt, body, tint=False):
    # Heading above, photo on the left, text on the right
    return f'<section{" class=tint" if tint else ""}><div class="in"><h2>{heading}</h2><div class="split flip">{pic(img, alt)}<div class="txt">{body}</div></div></div></section>'

# Keep these five the same length, so the columns line up
STEPS = '<ol class="steps">' + "".join(f'<li><h3>{t}</h3><p>{d}</p><small>{e}</small></li>' for t, d, e in [
 ("Fit check", "Answer five quick questions about your company and its tools.", "Takes two minutes"),
 ("Sizing", "We count what is in your tools with you. Nothing gets copied.", "15 minutes at a time"),
 ("Your decision", "A named buyer sends a written offer. You and your lawyer decide.", "Say no any time"),
 ("Contribution", "Connect what you approved. Personal details come out first.", "Then you get paid"),
 ("Know-How Report", "Get a short report on how your industry solves hard problems.", "Yours either way"),
]) + '</ol>'

CHAT = '''<figure class="chat" aria-label="Example: how one late order got saved"><figcaption>How one late order got saved</figcaption>
<div class="b sys"><span>Order system</span>Order 4471 is delayed.</div>
<div class="b me"><span>Team chat</span>Don't split it. They sent half a load back last time.</div>
<div class="b me two"><span>Team chat</span>Dana has room on Tuesday's truck. I'll call her.</div>
<div class="b sys"><span>Order system</span>Order 4471 delivered in full.</div>
<p class="fine">Made-up example. Labs pay for the middle.</p></figure>'''

PAY = [("Manufacturing","20 or more",100,1500),("Game studio","10 or more",100,1000),("Construction","50 or more",115,1000),("Design and web agency","10 or more",20,890),("Video production","5 or more",95,870),("Consumer brand","10 or more",30,800),("Cybersecurity","20 or more",20,750),("Software company","15 or more",50,500),("Publisher","10 or more",35,370),("Consulting","10 or more",150,300),("Call center","50 or more agents",20,250)]
PAY = [(title(p[0]),) + p[1:] for p in PAY]
def money(k): return f'${k/1000:g} million' if k >= 1000 else f'${k},000'
def paychart():
    out = '<div class="pay" role="list">'
    for n, size, lo, hi in PAY:
        out += f'<div role="listitem"><p><strong>{n}</strong><span>{size} people</span></p><div class="track"><i style="left:{lo/15:.1f}%;width:{(hi-lo)/15:.1f}%"></i></div><p class="amt">{money(lo)} to {money(hi)}</p></div>'
    return (out + '</div>').replace('agents people', 'agents')


def mega():
    # The Industries menu in the header
    return '<div class="mega"><div class="in"><div class="cols">' + "".join(f'<div><b>{g}</b>' + "".join(f'<a href="{{{{{s}}}}}">{BY[s]["name"]}</a>' for s in items) + '</div>' for g, items in GROUPS) + '</div><p><a href="{{industries}}">See All Industries</a><a href="{{closing}}">Closing a Company?</a></p></div></div>'

GROUP_PICS = [("build","Construction crew on a job site"),("software","Team working on laptops"),("move","Warehouse full of orders"),("serve","Three people talking in a meeting")]
def columns():
    return '<div class="inds">' + "".join(f'<div>{pic(p, alt)}<h2>{g}</h2><ul>' + "".join(f'<li><a href="{{{{{s}}}}}"><strong>{BY[s]["name"]}</strong><span>{BY[s]["hint"]}</span></a></li>' for s in items) + '</ul></div>' for (g, items), (p, alt) in zip(GROUPS, GROUP_PICS)) + '</div>'

def tiles():
    return '<div class="tiles">' + "".join(f'<a href="{{{{{s}}}}}">{pic(s, BY[s]["alt"])}<strong>{BY[s]["name"]}</strong><span>{BY[s]["hint"]}</span></a>' for s in TOP) + '</div>'

def industry_page(d):
    n, group = d["name"], next(g for g in GROUPS if d["slug"] in g[1])
    if d["pay"]:
        lo, hi, size = d["pay"]
        figs = [(lo, "Low end one large buyer has published"), (hi, "High end from that same buyer"), (size, "The company size those figures are for")]
        note = "Smaller companies can still qualify with other buyers, starting at 15 people. These figures are from October 2026 and are not an offer from NSBM."
        if d["slug"] in ("video-production", "game-studios", "agencies", "publishing", "ecommerce-brands", "consulting", "software-saas"):
            note = "We work with companies of 15 or more people. These figures are from October 2026 and are not an offer from NSBM."
    else:
        figs = [("$20,000", "Low end buyers publish in any industry"), ("$3 million+", "High end for large or unusual records"), ("15 people", "The smallest company we take on")]
        note = f"We haven't found a published range just for this industry yet, so these cover all of them. You see your own number in writing before you decide."
    rows = "".join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in d["teach"])
    outs = "".join(f'<li>{o}</li>' for o in d["out"])
    others = " ".join(f'<a href="{{{{{s}}}}}">{BY[s]["name"]}</a>' for s in group[1] if s != d["slug"])
    wide = f'<div class="wideph">{pic("site","Construction crew standing on a new concrete deck, seen from above")}</div>' if d["slug"] == "construction" else ""
    faq = [d["faq"][0], ("How much can we get paid?", (f"One large buyer publishes a range of {d['pay'][0]} to {d['pay'][1]} for this industry. " if d["pay"] else "Across all industries, published offers run from about $20,000 to more than $3 million. ") + "Yours depends on your size, your years of records and how complete they are.")] + d["faq"][1:]
    return dict(title=f'{n}: get paid for your know-how', desc=f'{d["lead"]} See who qualifies, what it can pay and what stays out.', nav="industries", body=f'''
<section class="hero"><div class="in split"><div>
<p class="crumb"><a href="{{{{industries}}}}">Industries</a> / {n}</p>
<h1><span class="d">AI labs pay for</span> {d["h1"]}.</h1>
<p class="lead">{d["lead"]}</p>
<p class="btns"><a class="btn" href="{{{{fit-check}}}}" data-ind="{n}">See if you qualify</a><a class="btn alt" href="{{{{pay}}}}">See what it pays</a></p>
</div>
{shot(d["slug"], d["alt"], d["src"], d["msg"])}
</div></section>
<section class="money"><div class="in"><h2><span class="d">What it</span> can pay</h2><div class="figs">{"".join(f"<div><b>{a}</b><p>{b}</p></div>" for a, b in figs)}</div><p>{note}</p></div></section>
<section><div class="in"><h2>What your records teach</h2><div class="scroll"><table class="stack"><thead><tr><th>Record</th><th>What AI Learns From It</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>
{wide}<section class="tint"><div class="in cols2"><div><h2>Good fit</h2><ul class="yes"><li>15 or more people</li><li>{d["fit"]}</li><li>Records in software, mostly in English</li><li>Based in the US, Canada or the UK</li></ul></div><div><h2>What stays out</h2><ul class="no">{outs}</ul></div></div></section>
<section><div class="in"><h2>How it works</h2>{STEPS}</div></section>
{questions("Questions you may have", faq, True, '<p><a href="{{{{protections}}}}">See how you are protected</a></p>'.replace("{{{{","{{").replace("}}}}","}}"))}
<section class="near"><div class="in"><h2>More in {group[0]}</h2><p>{others}</p></div></section>
{cta("Find out what your know-how is worth","Five questions, two minutes and nothing to upload.",ind=n)}''')

PAGES = {}
PAGES["index"] = dict(title=f"{NAME}: get paid for what your company knows", desc="AI labs pay established companies for the know-how in their everyday records. See if a company with 15 or more people qualifies, what it pays and how you are protected.", nav="", body=f'''
<section class="hero"><div class="in split"><div>
<h1><span class="d">AI labs pay for</span> what companies like yours know.</h1>
<p class="lead">The teams training the next generation of AI are looking for established companies to learn from. Buyers publish offers from $20,000 to more than $3 million.</p>
<p class="btns"><a class="btn" href="{{{{fit-check}}}}">See if you qualify</a><a class="btn alt" href="{{{{pay}}}}">See what it pays</a></p>
<p class="fine">For companies with 15 or more people. No patient records, ever.</p>
</div>
{shot("warehouse","Two coworkers talking as they walk through a warehouse","Team chat, 8:20 am","Don't split the shipment. Call Dana, she has room on the Tuesday truck.")}
</div></section>
<section class="money"><div class="in"><h2><span class="d">What it</span> can pay</h2>
<div class="figs"><div><b>$20,000</b><p>Low end buyers have published</p></div><div><b>$3 million+</b><p>High end for unusual records</p></div><div><b>15 people</b><p>Smallest company we take on</p></div></div>
<p>You see your number in writing before you decide. <a href="{{{{pay}}}}">See ranges by industry</a></p></div></section>
<section><div class="in split"><div><h2><span class="d">Your work is</span> the part AI has never seen</h2><p class="lead">AI learned from what's on the public internet: websites, books and articles. It can explain what a late shipment is. It has never seen how a team like yours actually saves one.</p><p class="lead">That know-how sits in your messages, tickets and files, where AI can't learn from it. You spent years building it, and AI labs will pay for the chance to study it.</p></div>
{CHAT}
</div></section>
<section class="tint"><div class="in"><h2>How it works</h2>{STEPS}</div></section>
<section><div class="in"><h2><span class="d">Find your</span> industry</h2>{tiles()}<p class="mid"><a class="btn alt" href="{{{{industries}}}}">See all industries</a></p></div></section>
<section class="tint"><div class="in split"><div><h2><span class="d">You stay</span> in control</h2><ul class="yes"><li>You choose what goes in and what stays out</li><li>Personal details are swapped out before training</li><li>Payroll, HR, medical and legal files stay out</li><li>Nothing leaves your systems until you sign</li></ul><p class="btns"><a class="btn alt" href="{{{{protections}}}}">See your protections</a></p></div>{pic("review","Two people going over a printed agreement")}</div></section>
{questions("Questions owners ask first",[
 ("Am I selling my company?","No. You license a copy of selected records to an AI company for training. You keep your company and you still own your records."),
 ("Is this legal?","Yes, when you have the right to share the records. We check that with you first, anything in doubt stays out, and your lawyer reviews the offer."),
 ("Is AI going to replace us?","AI is coming to every industry. This is a chance for it to learn from people who know the work, and for those people to get paid."),
 ("Can I back out?","Yes, any time before you sign. After that, your contract sets the terms."),
],False,'<p><a href="{{faq}}">Read all questions</a></p>')}
{cta("Find out what your know-how is worth","Five questions, two minutes and nothing to upload.")}''')

PAGES["industries"] = dict(title="Industries we work with", desc="Twenty-four industries where AI labs pay for company know-how. Find yours to see who qualifies, what it can pay and what stays out.", nav="industries", body=f'''
<section class="hero small"><div class="in"><h1><span class="d">Find your</span> industry.</h1><p class="lead">Every industry solves problems its own way, and that is what AI labs want to learn. Pick yours to see which records matter, what it can pay and what should stay out.</p></div></section>
<section class="up"><div class="in">{columns()}</div></section>
{cta("Don't see your industry?","Take the fit check anyway and tell us what you do.")}''')

for d in ALL:
    PAGES[d["slug"]] = industry_page(d)

PAGES["how-it-works"] = dict(title=f"How {NAME} works", desc="Five steps from fit check to payment, what your team does at each one, and where you can stop.", nav="how-it-works", body=f'''
<section class="hero small"><div class="in split"><div><h1><span class="d">Nothing leaves your systems</span> until you sign.</h1><p class="lead">You start with five questions. If you fit, we look at your tools together to see how much is there. Then a buyer puts an offer in writing, and you decide with your lawyer. Until you say yes, nothing is copied and you owe nothing.</p></div>{pic("laptop","Man working on a laptop at a warehouse desk")}</div></section>
<section class="up"><div class="in">{STEPS}</div></section>
<section class="tint"><div class="in split even"><div><h2>How personal details come out</h2></div><div><p>Every name, email address and phone number is swapped for a made-up one. If Maria Lopez is in 400 emails, one made-up person takes her place in all of them. The story still makes sense without her.</p><p><a href="{{{{protections}}}}">See the three passes</a></p></div></div></section>
<section><div class="in"><h2>What we need from your team</h2><div class="scroll"><table class="stack"><thead><tr><th>Who</th><th>What They Do</th></tr></thead><tbody><tr><td>Owner or CEO</td><td>Makes the decision and signs</td></tr><tr><td>Whoever runs your software</td><td>Joins the sizing sessions and connects your tools</td></tr><tr><td>Your lawyer</td><td>Reviews your contracts and the offer</td></tr></tbody></table></div></div></section>
{side("Who does what","serve","Three people talking in a meeting","<p><strong>You</strong> choose the records and approve every step.</p><p><strong>The buyer</strong> is an AI company. It licenses a copy of your records directly from you, and it pays you.</p><p><strong>NSBM</strong> introduces you and runs the sizing, paperwork and payment steps. We never buy your data or your company.</p>",True)}
{cta("Start with the fit check","If you are not a match, we will tell you right away.")}''')

PAGES["pay"] = dict(title="How much is your company's data worth to AI?", desc="Published ranges by industry for company records used to train AI, what raises or lowers an offer, and when you get paid.", nav="pay", body=f'''
<section class="hero small"><div class="in split"><div><h1><span class="d">How much is</span> your company's know-how worth to AI?</h1><p class="lead">Published ranges run from about $20,000 to more than $3 million for one company. Your size, your history and how complete your records are make the difference.</p></div>{pic("factory","Crew walking through a warehouse")}</div></section>
<section class="up"><div class="in"><h2>Published ranges by industry</h2>{paychart()}<p class="fine">One large AI data buyer published these ranges in October 2026, with the company size it asks for. Other buyers differ. These are not offers from NSBM.</p></div></section>
<section class="tint"><div class="in cols2"><div><h2>What raises an offer</h2><ul class="yes"><li>Three or more years of records</li><li>Several tools that tell one story</li><li>Chat and email, not only final documents</li><li>Work you can follow from start to finish</li></ul></div><div><h2>What lowers it</h2><ul class="no"><li>Gaps from switching software</li><li>Final files with no drafts or discussion</li><li>Many contracts that restrict sharing</li><li>Accounts that were already deleted</li></ul></div></div></section>
{side("When the money arrives","papers","Two people reviewing a document at a table","<p>You are paid after your records are delivered and checked, on the dates in your contract. One large buyer describes up to 30 days to review, then payment within 30 days of the invoice.</p><p>Ask two things before you sign. What happens if the buyer turns down part of the records? Can you license the same records again?</p>")}
{cta("Get a real number","The fit check is the first step toward a written offer.")}''')

PAGES["protections"] = dict(title="How your company is protected when you license data to AI", desc="How personal details are removed, how we check what you can share, and how you stay in control when you license company records for AI training.", nav="protections", body=f'''
<section class="hero small"><div class="in split"><div><h1><span class="d">You stay</span> in control.</h1><p class="lead">You pick which records go in and which never leave. You know the buyer's name before you agree to anything. You still own your records afterward, because you are licensing a copy, not selling the originals.</p></div>{pic("review","Two people going over a printed agreement")}</div></section>
<section class="up"><div class="in"><h2><span class="d">Personal details</span> come out first</h2><p class="one">Every name, email address and phone number is swapped for a made-up one, in three passes.</p>
<ol class="steps three"><li><h3>A program swaps them</h3><p>It finds personal details in every file and puts made-up ones in their place.</p></li><li><h3>A second AI tool rechecks</h3><p>It rereads the files for anything the first pass missed, like a misspelled name.</p></li><li><h3>A person reviews the tricky ones</h3><p>When the software isn't sure about something, a person looks and decides.</p></li></ol></div></section>
<section class="tint"><div class="in"><h2>More ways you're covered</h2><div class="four">
<div><h3>We check what you can share</h3><p>Some contracts and privacy policies limit sharing. We go through yours before there is an offer, and anything in doubt stays out.</p></div>
<div><h3>Sensitive files stay out</h3><p>Payroll, HR, medical and legal files are left out completely. So is anything else you would rather keep to yourself.</p></div>
<div><h3>Your edge stays yours</h3><p>Keep your pricing, formulas and trade secrets out. AI tools get better for everyone, so share how you work, not what's secret.</p></div>
<div><h3>You can say no until you sign</h3><p>Walk away at any step before that. AI training can't be undone afterward, so take your time and bring your lawyer.</p></div>
</div></div></section>
<section><div class="in split even"><div><h2>What you'll have before you sign</h2></div><ul class="yes"><li>The buyer's name</li><li>The amount, and when it is paid</li><li>A list of what is included and what is not</li><li>What the buyer can and can't do with your records</li><li>The date the raw files are deleted</li></ul></div></section>
{cta("See if you qualify","Five questions, two minutes and nothing to upload.","Start the fit check")}''')

PAGES["closing"] = dict(title="Closing your company? Your know-how can still pay you", desc="What a startup or company that is winding down can do with its records before the accounts are deleted.", nav="", body=f'''
<section class="hero small"><div class="in split"><div><h1><span class="d">Closing your company?</span> What it learned can still pay you.</h1><p class="lead">Your code, tickets, chat and documents may be worth something to an AI lab. Once the accounts are deleted, that chance is gone.</p><p class="btns"><a class="btn" href="{{{{fit-check}}}}">See if you qualify</a></p></div>{pic("office","Empty office with rows of desks")}</div></section>
<section class="up"><div class="in"><h2>Do these before you cancel anything</h2><ol class="steps three"><li><h3>Keep the accounts alive</h3><p>Keep email, chat, tickets, code and shared drives running. Even a cheaper plan can erase history.</p></li><li><h3>Find out who has to agree</h3><p>Lenders, investors or a court may have a say, and may be paid first. Ask your lawyer.</p></li><li><h3>Check your promises</h3><p>Your privacy policy and your customer contracts still count after the company closes.</p></li></ol></div></section>
{side("What to expect","talk","Two people going over a document together","<p>Closing startups usually see smaller offers than companies with a long history. One founder told MIT Technology Review in October 2026 that the company's code brought about $25,000. About $15,000 more was pending for its workspace data.</p><p>We work with companies that have, or had, 15 or more people. Not every buyer takes closed companies, so we check that first.</p>",True)}
{cta("Check before the accounts are gone","Five questions, two minutes and nothing to upload.")}''')

PAGES["faq"] = dict(title=f"Questions about {NAME}", desc="Plain answers on selling or licensing company data to AI labs: legality, privacy, pay, employees, ownership and timing.", nav="faq", body=f'''
<section class="hero small"><div class="in split"><div><h1>Plain answers.</h1><p class="lead">Here is what owners ask us about money, the law, AI and how much work this takes. If your question is not here, write to hello@nsbm.ai.</p></div>{pic("talk","Two people going over a document together")}</div></section>
{questions("Money",[
 ("How much can my company get paid?","Published ranges run from about $20,000 to more than $3 million. Size, years of records and industry matter most. <a href='{{pay}}'>See ranges by industry</a>."),
 ("When do I get paid?","After your records are delivered and checked, on the dates in your contract with the buyer."),
 ("Does the money come from NSBM?","It comes from the AI company that licenses your records. NSBM runs the process between you."),
])}
{questions("Law and privacy",[
 ("Is it legal to license company data for AI training?","It can be, when you have the right to share the records and you keep your privacy promises. Contracts, privacy laws and software terms all matter. This page is not legal advice, so please ask your lawyer to review it."),
 ("Could a personal detail still be missed?","It's possible. No one can promise to catch every detail across millions of messages. That is why there are three passes, and why the most sensitive files never go in."),
 ("What if a customer contract says we can't share?","That customer's records come out. The rest can still go ahead."),
 ("Do I still own my data?","Yes. You license a copy. The originals stay yours."),
 ("Do you take medical records?","No. We do not take patient records or work with companies whose records depend on them."),
],True)}
{questions("AI and your business",[
 ("What does the AI company do with it?","It trains and tests AI on how real work gets done: following a problem across tools, making a call and finishing the job."),
 ("Is AI going to replace us?","AI is coming to every industry. This is a chance for it to learn from people who know the work, and for those people to get paid."),
 ("Will it copy my business?","AI labs want patterns of work, not a copy of your company. Models can sometimes repeat things they were trained on, so keep true secrets out."),
 ("Should I tell my employees?","We suggest it, early and in your own words. Rules vary by state, contract and union agreement, so ask your lawyer."),
])}
{questions("Taking part",[
 ("Who qualifies?","Companies with 15 or more people and several years of records kept in software, mostly in English. Some buyers ask for 30 or 50 people."),
 ("How much work is it?","A two-minute fit check, a few sessions of about 15 minutes, and time with your lawyer."),
 ("Can a broker or lender refer us?","Yes. <a href='https://nsbm.ai/referrers'>See how referrals work</a>."),
],True)}
{cta("Ready to check?","Five questions, two minutes and nothing to upload.")}''')

opts = ''.join(f'<option>{i}</option>' for i in sorted(d['name'] for d in ALL))
PAGES["fit-check"] = dict(title=f"Fit check: {NAME}", desc="Five questions to see if your company can get paid for its know-how. No uploads and no logins.", nav="", body=f'''
<section class="hero small"><div class="in"><h1>See if you qualify</h1><p class="lead">Five questions. No uploads, no logins, and an answer on this page.</p></div></section>
<section><div class="in form"><form id="fit" novalidate>
<label for="f-ind">What does your company do?</label><select id="f-ind" required><option value="">Choose an industry</option>{opts}<option value="other">Something else</option><option value="health">Healthcare, or anything with patient records</option></select>
<fieldset><legend>How many people work there, or did at your peak?</legend><div class="opts">{''.join(f'<label><input type="radio" name="size" id="f-s{i}" value="{v}"><span>{v}</span></label>' for i,v in enumerate(["1 to 14","15 to 29","30 to 100","101 to 500","More than 500"]))}</div></fieldset>
<fieldset><legend>How many years of records do you have in software?</legend><div class="opts">{''.join(f'<label><input type="radio" name="years" id="f-y{i}" value="{v}"><span>{v}</span></label>' for i,v in enumerate(["Under 1","1 to 2","3 to 5","More than 5"]))}</div></fieldset>
<fieldset><legend>Which of these do you use? Pick all that apply.</legend><div class="opts">{''.join(f'<label><input type="checkbox" name="tools" id="f-t{i}" value="{v}"><span>{v}</span></label>' for i,v in enumerate(["Work email","Team chat","Project or ticket tool","Customer database","Accounting","Shared drive","Code or design files"]))}</div></fieldset>
<fieldset><legend>Where is the company today?</legend><div class="opts">{''.join(f'<label><input type="radio" name="state" id="f-c{i}" value="{v}"><span>{v}</span></label>' for i,v in enumerate(["Running","Winding down","Already closed"]))}</div></fieldset>
<p class="err" id="f-err" role="alert"></p><button class="btn" type="submit">See my answer</button></form>
<div id="result" tabindex="-1" hidden></div></div></section>''')
