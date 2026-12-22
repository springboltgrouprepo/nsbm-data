# Page content. {{name}} becomes a link to that page. NAME is the program name: change it once here.
NAME = "The Know-How Program"
SHORT = "Know-How Program"
REPORT = "Know-How Report"

def faq(items):
    return '<div class="faq">' + ''.join(f'<div><h3>{q}</h3><p>{a}</p></div>' for q, a in items) + '</div>'

def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><h3>{t}</h3><p>{d}</p><small>{e}</small></li>' for t, d, e in items) + '</ol>'

def thread(title, rows, note):
    out = f'<figure class="thread"><figcaption>{title}</figcaption>'
    for kind, src, time, text in rows:
        tag = '<b>The Know-How</b>' if kind == 'know' else ''
        out += f'<div class="msg {kind}"><p class="src"><span>{src}</span><time>{time}</time></p><p>{text}</p>{tag}</div>'
    return out + f'<p class="fine">{note}</p></figure>'

STEPS = steps([
 ("Fit check", "Answer five questions about your company.", "Two minutes. No uploads."),
 ("Sizing", "We look at your tools together and count what's there. Nothing is copied.", "About 15 minutes at a time."),
 ("Your decision", "You get a written offer from a named buyer, with the terms and risks on one plain page.", "Say no any time."),
 ("Contribution", "You sign and connect only what you approved. Personal details come out, then you get paid.", "Paid on your contract's dates."),
 (REPORT, "You get a short report on how companies like yours handle a hard problem.", "Yours even if you said no."),
])

def pic(name, alt, cls=""):
    return f'<img class="ph {cls}" src="img/{name}.jpg" alt="{alt}" loading="lazy">'

def shot(name, alt, src, text):
    # Hero photo with one real-sounding message laid over it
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

def cta(h, p, label="See if you qualify", href="fit-check"):
    return f'<section class="cta"><div class="in"><h2>{h}</h2><p>{p}</p><p class="btns"><a class="btn" href="{{{{{href}}}}}">{label}</a></p></div></section>'

INDUSTRIES = [
 ("Build and make", ["Commercial construction","Manufacturing","Engineering and architecture","Roofing, HVAC and field service","Solar and energy services"]),
 ("Software and media", ["Software and SaaS","Game studios","Marketing and design agencies","IT services and cybersecurity","Video production","Publishing"]),
 ("Move and sell", ["Freight and logistics","Wholesale distribution","E-commerce and consumer brands","Auto parts and repair","Agriculture and food production"]),
 ("Serve and advise", ["Commercial insurance agencies","Consulting","Call centers","Staffing and recruiting","Commercial real estate","Hotels and travel","Telecom services","Events and trade shows"]),
]
INDUSTRIES = [(title(g), [title(i) for i in items]) for g, items in INDUSTRIES]
GROUP_PICS = [("build","Construction crew on a job site"),("software","Team working on laptops"),("move","Warehouse full of orders"),("serve","Three people talking in a meeting")]
def industries():
    out = '<div class="inds">'
    for (g, items), (p, alt) in zip(INDUSTRIES, GROUP_PICS):
        out += f'<div>{pic(p, alt)}<h3>{g}</h3><ul>'
        for i in items:
            out += '<li><a href="{{construction}}"><strong>'+i+'</strong></a></li>' if i == "Commercial Construction" else '<li><a href="{{fit-check}}" data-ind="'+i+'">'+i+'</a></li>'
        out += '</ul></div>'
    return out + '</div>'

PAY = [("Manufacturing","20 or more",100,1500),("Game studio","10 or more",100,1000),("Construction","50 or more",115,1000),("Design and web agency","10 or more",20,890),("Video production","5 or more",95,870),("Consumer brand","10 or more",30,800),("Cybersecurity","20 or more",20,750),("Software company","15 or more",50,500),("Publisher","10 or more",35,370),("Consulting","10 or more",150,300),("Call center","50 or more agents",20,250)]
PAY = [(title(p[0]),) + p[1:] for p in PAY]
def money(k): return f'${k/1000:g} million' if k >= 1000 else f'${k},000'
def paychart():
    out = '<div class="pay" role="list">'
    for n, size, lo, hi in PAY:
        out += f'<div role="listitem"><p><strong>{n}</strong><span>{size} people</span></p><div class="track"><i style="left:{lo/15:.1f}%;width:{(hi-lo)/15:.1f}%"></i></div><p class="amt">{money(lo)} to {money(hi)}</p></div>'
    return (out + '</div>').replace('agents people', 'agents')

PAGES = {}
PAGES["index"] = dict(title=f"{NAME}: get paid for what your company knows", desc="AI labs pay established companies for the know-how in their everyday records. See if a company with 15 or more people qualifies, what it pays and how you are protected.", nav="", body=f'''
<section class="hero"><div class="in split"><div>
<h1>AI labs pay for what companies like yours know.</h1>
<p class="lead">The teams training the next generation of AI are looking for established companies to learn from. Buyers publish offers from $20,000 to more than $3 million.</p>
<p class="btns"><a class="btn" href="{{{{fit-check}}}}">See if you qualify</a><a class="btn alt" href="{{{{pay}}}}">See what it pays</a></p>
<p class="fine">For companies with 15 or more people. No patient records, ever.</p>
</div>
{shot("warehouse","Two coworkers talking as they walk through a warehouse","Team chat, 8:20 am","Don't split the shipment. Call Dana, she has room on the Tuesday truck.")}
</div></section>

<section class="money"><div class="in"><h2>What it can pay</h2>
<div class="figs"><div><b>$20,000</b><p>Low end of what buyers publish for one company</p></div><div><b>$3 million+</b><p>High end, for large or unusual records</p></div><div><b>15 people</b><p>The smallest company we take on</p></div></div>
<p>You see your number in writing before you decide. <a href="{{{{pay}}}}">See ranges by industry</a></p></div></section>

<section><div class="in split"><div><h2>Your work is the part AI has never seen</h2><p class="lead">AI has read the internet. It has never watched your team save a late order.</p><p class="lead">That judgment is sitting in your messages, tickets and files. It took years to build, and AI labs will pay to learn from it.</p></div>
{thread("How one late order got saved", [
 ("seen","Order system","8:12 am","Order 4471 is delayed."),
 ("know","Team chat","8:20 am","Don't split the shipment. Last time they rejected half a load. Call Dana."),
 ("know","Email","9:05 am","We can hold your price if you take delivery Tuesday before 10."),
 ("seen","Order system","Tuesday","Order 4471 delivered in full."),
], "Made-up example. Labs pay for the middle.")}
</div></section>

<section class="tint"><div class="in"><h2>How it works</h2>{STEPS}</div></section>

<section><div class="in"><h2>Find your industry</h2>{industries()}<p>Winding down? <a href="{{{{closing}}}}">See what a closing company can do</a></p></div></section>

<section class="tint"><div class="in split"><div><h2>You stay in control</h2><ul class="yes"><li>You choose what goes in and what stays out</li><li>Names and personal details are swapped out before AI training</li><li>Payroll, HR, medical and legal files are never included</li><li>Nothing leaves your systems until you sign</li></ul><p class="btns"><a class="btn alt" href="{{{{protections}}}}">See your protections</a></p></div>{pic("review","Two people going over a printed agreement")}</div></section>

<section><div class="in"><h2>Questions owners ask first</h2>{faq([
 ("Am I selling my company?","No. You license a copy of selected records to an AI company for training. You keep your company and you still own your records."),
 ("Is this legal?","Yes, when you have the right to share the records. We check that with you first, anything in doubt stays out, and your lawyer reviews the offer."),
 ("Is AI going to replace us?","AI is coming to every industry. This is a chance for it to learn from people who know the work, and for those people to get paid."),
 ("Can I back out?","Yes, any time before you sign. After that, your contract sets the terms."),
])}<p><a href="{{{{faq}}}}">Read all questions</a></p></div></section>
{cta("Find out what your know-how is worth","Five questions, about two minutes, and nothing to upload.")}''')

PAGES["construction"] = dict(title=f"Construction {SHORT}: get paid for project know-how", desc="AI labs pay established contractors for the know-how in RFIs, change orders, daily logs and closeouts. Who qualifies, what it pays and what stays out.", nav="", body=f'''
<section class="hero"><div class="in split"><div>
<p class="crumb"><a href="{{{{index}}}}">Home</a> / Commercial Construction</p>
<h1>AI labs pay for what your job sites taught you.</h1>
<p class="lead">AI can define a change order. It has never had to decide whether to absorb one. Labs are looking for contractors whose finished projects show how those calls get made.</p>
<p class="btns"><a class="btn" href="{{{{fit-check}}}}" data-ind="Commercial Construction">See if you qualify</a><a class="btn alt" href="#pays" data-jump="pays">See what it pays</a></p>
<p class="fine">For contractors with 15 or more people and finished projects on file.</p>
</div>
{shot("plans","Three builders going over plans on a job site","Superintendent, chat","If we wait we lose the ceiling crew for two weeks. Frame around it and leave the access panel.")}
</div></section>

<section class="money" id="pays"><div class="in"><h2>What contractors are offered</h2>
<div class="figs"><div><b>$115,000</b><p>Low end one large buyer publishes for contractors</p></div><div><b>$1 million</b><p>High end from the same buyer</p></div><div><b>50+ people</b><p>The company size those figures are for</p></div></div>
<p>With 15 to 49 people you can still qualify with other buyers, and those offers vary. These figures were published in October 2026 and are not an offer from NSBM.</p></div></section>

<section><div class="in"><h2>What your records teach</h2><div class="scroll"><table class="stack"><thead><tr><th>Record</th><th>What AI Learns From It</th></tr></thead><tbody>
<tr><td>RFIs and Submittals</td><td>How field problems get asked, answered and closed</td></tr>
<tr><td>Change Orders</td><td>When to push, price or absorb a cost</td></tr>
<tr><td>Daily Logs and Photos</td><td>How a plan changes when it meets weather and people</td></tr>
<tr><td>Schedules and Estimates</td><td>How experienced teams plan a job</td></tr>
<tr><td>Team Chat and Email</td><td>The reasons behind all of the above</td></tr>
</tbody></table></div></div></section>

<div class="wideph">{pic("site","Construction crew standing on a new concrete deck, seen from above")}</div>

<section><div class="in cols2"><div><h2>Good fit</h2><ul class="yes"><li>15 or more people, not counting field subs</li><li>Three or more years of finished projects</li><li>Project files kept in software, mostly in English</li><li>Based in the United States, Canada or the UK</li></ul></div><div><h2>What stays out</h2><ul class="no"><li>Drawings the architect owns, unless they agree in writing</li><li>Subcontractor bids and supplier pricing</li><li>Payroll and injury reports</li><li>Homeowners' names, addresses and photos</li><li>Files an owner contract restricts</li></ul></div></div></section>

<section class="tint"><div class="in"><h2>How it works</h2>{STEPS}</div></section>

<section><div class="in"><h2>Questions contractors ask</h2>{faq([
 ("How much can a construction company get paid for its data?","One large buyer publishes a range of $115,000 to $1 million for contractors with 50 or more people. Your offer depends on how many finished projects you have and how complete the files are."),
 ("Can we share project files if the architect owns the drawings?","Usually not the drawings, unless the architect agrees in writing. RFIs, change orders, daily logs and schedules may still qualify, depending on your owner contracts."),
 ("Do open jobs count?","Finished ones matter most, because AI needs to see how things turned out. Leave live bids out."),
 ("Will this help our competitors?","AI tools could get better for everyone in construction. Your bids, margins and client names don't have to be part of it. You choose what goes in."),
 ("Do we have to tell our crew?","Rules vary by state, contract and union agreement, so ask your lawyer. We suggest telling them either way."),
 ("When would we get paid?","After the data is verified, on the dates in your contract. You see those dates before you sign."),
])}<p><a href="{{{{protections}}}}">See how your company is protected</a></p></div></section>
{cta("See what your finished jobs are worth","Five questions, about two minutes, and nothing to upload.")}''')

PAGES["how-it-works"] = dict(title=f"How {NAME} works", desc="Five steps from fit check to payment, what your team does at each one, and where you can stop.", nav="How it works", body=f'''
<section class="hero small"><div class="in split"><div><h1>Nothing leaves your systems until you sign.</h1><p class="lead">The first three steps cost you a little time and commit you to nothing.</p></div>{pic("laptop","Man working on a laptop at a warehouse desk")}</div></section>
<section><div class="in">{STEPS}</div></section>
<section class="tint"><div class="in split even"><div><h2>How personal details come out</h2></div><div><p>Every name, email address and phone number is swapped for a made-up one. If Maria Lopez is in 400 emails, the same made-up person takes her place in all 400. The story still makes sense, and Maria is not in it.</p><p><a href="{{{{protections}}}}">See the three passes</a></p></div></div></section>
<section><div class="in"><h2>What we need from your team</h2><div class="scroll"><table class="stack"><thead><tr><th>Who</th><th>What They Do</th></tr></thead><tbody><tr><td>Owner or CEO</td><td>Decides, and signs if the answer is yes</td></tr><tr><td>Whoever runs your software</td><td>Joins the sizing sessions and connects approved tools</td></tr><tr><td>Your lawyer</td><td>Reviews customer contracts, privacy promises and the offer</td></tr></tbody></table></div></div></section>
<section class="tint"><div class="in split even"><div><h2>Who does what</h2></div><div><p>The buyer is an AI company that licenses a copy of your records directly from you. NSBM makes the introduction and runs the sizing, paperwork and payment steps. NSBM does not buy your data or your company.</p></div></div></section>
{cta("Start with the fit check","If you are not a match, we will tell you before you spend more time.")}''')

PAGES["pay"] = dict(title="How much is your company's data worth to AI?", desc="Published ranges by industry for company records used to train AI, what raises or lowers an offer, and when you get paid.", nav="What it pays", body=f'''
<section class="hero small"><div class="in split"><div><h1>How much is your company's know-how worth to AI?</h1><p class="lead">Published ranges run from about $20,000 to more than $3 million for one company. Size, history and complete records make the difference.</p></div>{pic("factory","Crew walking through a warehouse")}</div></section>
<section><div class="in"><h2>Published ranges by industry</h2>{paychart()}<p class="fine">Ranges one large AI data buyer published in October 2026, with the company size it asks for. Other buyers use different ranges and minimums. These are not offers from NSBM.</p></div></section>
<section class="tint"><div class="in cols2"><div><h2>What raises an offer</h2><ul class="yes"><li>Three or more years of records</li><li>Several tools that tell one connected story</li><li>Chat and email, not only finished documents</li><li>Work you can follow from start to outcome</li><li>Records mostly in English</li></ul></div><div><h2>What lowers it</h2><ul class="no"><li>Gaps from switching software</li><li>Only final files, with no drafts or discussion</li><li>Many customer contracts that restrict sharing</li><li>Accounts already deleted</li><li>A small team or a short history</li></ul></div></div></section>
<section><div class="in split even"><div><h2>When the money arrives</h2></div><div><p>Payment comes after your data is delivered and verified, on the dates in your contract. As one public example, a large buyer describes up to 30 days for review and then payment within 30 days of the invoice.</p><p>Ask two things before you sign: what happens if the buyer rejects part of the data, and whether you can license the same records to anyone else.</p></div></div></section>
{cta("Get a real number","The fit check is the first step toward a written offer.")}''')

PAGES["protections"] = dict(title="How your company is protected when you license data to AI", desc="How personal details are removed, how we check what you can share, and how you stay in control when you license company records for AI training.", nav="Your protections", body=f'''
<section class="hero small"><div class="in split"><div><h1>You stay in control.</h1><p class="lead">Your company, your records, your call. Here is how we keep it that way.</p></div>{pic("papers","Two people reviewing a document at a table")}</div></section>
<section><div class="in"><h2>Personal details come out first</h2><p class="wide">Before any AI training, every name, email address and phone number is swapped for a made-up one. It happens in three passes.</p>
<ol class="steps three"><li><h3>A program swaps them</h3><p>It finds personal details in every file and replaces them with made-up ones.</p></li><li><h3>A second AI tool rechecks</h3><p>It rereads the files and looks for anything the first pass missed, like a misspelled name.</p></li><li><h3>A person reviews the tricky ones</h3><p>When the software isn't sure, someone looks and decides.</p></li></ol>
<p>No process catches every single detail. That is why payroll, HR, medical and legal files are left out completely.</p></div></section>
<section class="tint"><div class="in"><h2>More ways you're covered</h2><div class="faq">
<div><h3>We check what you can share</h3><p>Some customer contracts and privacy policies limit sharing. We go through them with you before there is an offer. Anything in doubt stays out.</p></div>
<div><h3>Your edge stays yours</h3><p>AI tools get better for everyone, so keep pricing, formulas and trade secrets out. You choose every folder that goes in.</p></div>
<div><h3>You can say no until you sign</h3><p>Walk away at any step before that. Once an AI has been trained it can't be untrained, so take your time and bring your lawyer.</p></div>
<div><h3>Your team hears it from you</h3><p>We suggest telling employees early, in your own words.</p></div>
</div></div></section>
<section><div class="in split even"><div><h2>What you'll have before you sign</h2></div><ul class="yes"><li>The buyer's name</li><li>The amount, and when it is paid</li><li>A list of what is included and what is not</li><li>What the buyer can and can't do with your records</li><li>The date the raw files are deleted</li></ul></div></section>
{cta("See if you qualify","Five questions, about two minutes, and nothing to upload.","Start the fit check")}''')

PAGES["closing"] = dict(title="Closing your company? Your know-how can still pay you", desc="What a startup or company that is winding down can do with its records before the accounts are deleted.", nav="Closing a company", body=f'''
<section class="hero small"><div class="in split"><div><h1>Closing your company? What it learned can still pay you.</h1><p class="lead">Your code, tickets, chat and documents may be worth something to an AI lab. Once the accounts are deleted, they are worth nothing.</p><p class="btns"><a class="btn" href="{{{{fit-check}}}}">See if you qualify</a></p></div>{pic("office","Empty office with rows of desks")}</div></section>
<section><div class="in"><h2>Do these before you cancel anything</h2><ol class="steps three"><li><h3>Keep the accounts alive</h3><p>Pause the shutdown of email, chat, tickets, code and shared drives. Moving to a cheaper plan can erase history, so check first.</p></li><li><h3>Find out who has to agree</h3><p>Lenders, investors, a board or a court may have a say, and the money may go to creditors first. Ask your lawyer.</p></li><li><h3>Check your promises</h3><p>Your privacy policy and customer contracts still count after you close.</p></li></ol></div></section>
<section class="tint"><div class="in split even"><div><h2>What to expect</h2></div><div><p>Closing startups usually see smaller offers than companies with a long history. One founder told MIT Technology Review in October 2026 that his code brought about $25,000, with about $15,000 more pending for the company's workspace data.</p><p>We work with companies that have 15 or more people. If you were that size before the wind-down began, tell us. Not every buyer takes closed companies, and we will say so early.</p></div></div></section>
{cta("Check before the accounts are gone","Five questions, about two minutes.")}''')

PAGES["faq"] = dict(title=f"Questions about {NAME}", desc="Plain answers on selling or licensing company data to AI labs: legality, privacy, pay, employees, ownership and timing.", nav="Questions", body=f'''
<section class="hero small"><div class="in split"><div><h1>Plain answers</h1><p class="lead">If yours is not here, write to hello@nsbm.ai.</p></div>{pic("talk","Two people going over a document together")}</div></section>
<section><div class="in"><h2>Money</h2>{faq([
 ("How much can my company get paid?","Published ranges run from about $20,000 to more than $3 million. Size, years of records and industry matter most. <a href='{{pay}}'>See ranges by industry</a>."),
 ("When do I get paid?","After your data is delivered and verified, on the dates in your contract with the buyer."),
 ("Does the money come from NSBM?","It comes from the AI company that licenses your records. NSBM runs the process between you."),
])}</div></section>
<section class="tint"><div class="in"><h2>Law and privacy</h2>{faq([
 ("Is it legal to license company data for AI training?","It can be, when you have the right to share the records and you keep your privacy promises. Contracts, privacy laws and software terms all matter. This page is not legal advice, so have your lawyer review it."),
 ("What if a customer contract says we can't share?","That customer's records come out. The rest can still go ahead."),
 ("Do I still own my data?","Yes. You license a copy. The originals stay yours."),
 ("Do you take medical records?","No. We do not take patient records or work with companies whose records depend on them."),
])}</div></section>
<section><div class="in"><h2>AI and your business</h2>{faq([
 ("What does the AI company do with it?","It trains and tests AI on how real work gets done: following a problem across tools, making a call and finishing the job."),
 ("Is AI going to replace us?","AI is coming to every industry. This is a chance for it to learn from people who know the work, and for those people to get paid."),
 ("Will it copy my business?","AI labs want patterns of work, not a copy of your company. Models can sometimes repeat things they were trained on, so keep true secrets out."),
])}</div></section>
<section class="tint"><div class="in"><h2>Taking part</h2>{faq([
 ("Who qualifies?","Companies with 15 or more people, several years of records kept in software, mostly in English. Different buyers have different minimums, and some ask for 30 or 50 people."),
 ("How much work is it?","A two-minute fit check, a few sessions of about 15 minutes, and time with your lawyer."),
 ("Can a broker or lender refer us?","Yes. <a href='https://nsbm.ai/referrers'>See how referrals work</a>."),
])}</div></section>
{cta("Ready to check?","No uploads and no logins.")}''')

opts = ''.join(f'<option>{i}</option>' for g in INDUSTRIES for i in g[1])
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
