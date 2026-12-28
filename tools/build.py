import os, json, html
OUT='.'
SITE='https://www.mejorpuja.com'
def IMG(i,s=600):
    if i.startswith('L:'): return '/covers/'+i[2:]+('-sm.jpg' if s<=600 else '.jpg')
    if i.startswith('P:'): return f'https://m.media-amazon.com/images/P/{i[2:]}.01._SCLZZZZZZZ_.jpg'
    return f'https://m.media-amazon.com/images/I/{i}._SL{s}_.jpg'
PHOTO='https://m.media-amazon.com/images/S/amzn-author-media-prod/ov76loelnhqmgj3sops4312srh._SY600_.jpg'
AMZ_AUTHOR='https://www.amazon.com/author/eliasvance.mercadream1977'
LINKS=[('Amazon',AMZ_AUTHOR),('Goodreads','https://www.goodreads.com/author/show/74191379.Elias_Vance'),('StoryGraph','https://app.thestorygraph.com/authors/95c194b2-7db1-4649-b9a6-10225fd33ee9'),('BookBub','https://www.bookbub.com/search/authors?search=Elias%20Vance'),('X','https://x.com/EliasVanceBooks')]
B=[
# slug, title, subtitle, asin, img, genre, cat, hook, extra
('the-scorpion-never-disguises-itself','The Scorpion Never Disguises Itself','A Novel of Marriage, Murder and the Lies Only People Tell','B0HVPC2631','L:the-scorpion-never-disguises-itself','Psychological crime thriller','novel',
 "A scorpion kills the way it lives, in the open. People are the ones who hide.",
 "A camper is found dead in the Arizona desert with forty-four stings on his body. Detective Maren Hollis takes the case home to her husband, a university entomologist who can explain every one of them. Months later his mistress dies the same way, and there is no test on earth for scorpion venom in human tissue."),
('emily','Emily','A Novel of Africa, Love and the Lions Who Kept Her','B0HX4ZPB6V','L:emily','Historical fiction','novel',
 "It is not a story about being brave. She was scared nearly all the time, and she went anyway.",
 "Prairie Hill, Kansas, 2004. Emily Sutton is supposed to marry the insurance man's son by Christmas. Nine days after a broke wildlife filmmaker walks into the lobby of the old Sunflower Theater she is his wife, and two years later she is raising the last cub of a poisoned pride on a mountain in northern Kenya."),
('the-confession','The Confession','A Novel of Faith, Forbidden Love and the Secret He Could Never Tell','B0HX26MGYP','L:the-confession','Crime drama','novel',
 "He could hear every word. He could never use one.",
 "Every Saturday at twenty minutes to five the same woman kneels in Father Gabriel Brennan's confessional. She has taken $412,000 from the men who run drugs through Charleston's shrimp docks, she has given most of it to dying children, and she is not sorry. The seal of confession means Gabriel cannot let one word of it change anything he does."),
('my-beloved-criminal','My Beloved Criminal','A Novel Inspired by True Events','B0HVY53NTW','P:B0HVY53NTW','Historical crime','novel',
 "He stole my heart, honey. And he never gave it back.",
 "Chicago, 1933. Rose Lachance checks coats at a nightclub on North Clark Street until a polite, funny stranger leaves her a tip she will never forget. His real name is Johnny Calder, and he is the most wanted man in America. Thirty-six years later a young reporter drives north through the snow to ask her what really happened."),
('tamara-house','Tamara House','A Novel of Power, Secrets and the Woman Who Kept the Book','B0HTKJ5F7F','P:B0HTKJ5F7F','Historical saga','novel',
 "They called it Tamara House. Nobody said the name too loudly.",
 "Left at a New Jersey orphanage in 1944, Tamara grew up on three rules: nothing is free, make them need you, never love. From a Victorian house on the hill above the river she learned what every powerful man in the county wanted, and she wrote all of it down. On a November night in 1980 the house burned to the ground."),
('we-regret-the-delay','We Regret the Delay','A Novel of First Love and a Letter Lost for Fifty Years','B0HV2V3JRF','P:B0HV2V3JRF','Love story','novel',
 "A love letter lost for fifty years. A lifetime spent waiting for an answer.",
 "In a warehouse outside Atlanta, postal clerk Owen Marsh opens a water-stained envelope that was never delivered. Inside is a letter from 1977: a college boy promising to wait for a girl on the top step of a bandstand in a small Ohio town. She never read it, and Owen has a call of his own that he never made."),
('the-sacred-number-7','The Sacred Number 7','A Religious Conspiracy Thriller of Ancient Secrets','B0HV2BTDCB','P:B0HV2BTDCB','Conspiracy thriller','novel',
 "Seven doors. Six are locked. The seventh opens inward.",
 "Daniel Reed taught high school physics until a recurring dream and a promise made at his mother's deathbed turned him into the man ten million people watch. A stranger signing himself the Codebreaker is paying him to chase the number seven, from a sealed chamber beneath the Great Pyramid to a rabbi's house in Jerusalem. Everywhere Daniel goes, someone dies."),
('eva-braun','Eva Braun','The Beauty and the Beast: A Love Story in the Shadow of Hitler','B0HQQGPH95','81HgFx+pcGL','Historical fiction','novel',
 "Munich, 1929. A seventeen-year-old girl works quietly in a photography studio. Sixteen years later she will die in a bunker beneath a burning Berlin, the bride of the most hated man in history.",
 "A historical and psychological novel that reimagines the life of Eva Braun: the girl, the illusions, and the choices that led her to the heart of the deadliest regime the world has known."),
('a-letter-from-a-stranger','A Letter from a Stranger','A Novel','B0HSLW2NT6','81Z16pqixqL','Psychological thriller','novel',
 "Your wife was the last person to touch him.",
 "On a cold Monday morning in Houston, homicide detective Adam Hale finds an unstamped envelope in his mailbox. One typed page, signed only “A friend,” about a death everyone agreed was an accident. And about the woman he married."),
('the-ring-and-the-ledger','The Ring and the Ledger','A Novel','B0H3CYPMMG','813+9lUyqdL','Historical crime','novel',
 "Men think the ring is heavy. It weighs almost nothing.",
 "Chicago, 1929. The whole city fears Dom Castillo. Only one person knows what he is worth, down to the last penny: Maya Castillo, the quiet mind behind the most dangerous ledger in America."),
('shes-worth-it','She’s Worth It','The Twister Special: A Road Trip Crime Thriller','B0H63CVNX8','910XjH+HugL','Crime thriller','novel',
 "Ninety-six were ever built. Only one was his father’s.",
 "For eleven years Jack Mercer has kept his late father’s orange 1970 Mach 1 Twister Special in a Kansas City garage. He polishes it on Sundays and knows every scratch. He is about to learn what it is really worth."),
('2030','2030','A Vote for a New World… Or a Rule by Artificial Intelligence?','B0HSLTM4DQ','91QR0eKH0LL','Near-future thriller','novel',
 "At two minutes to midnight on the last night of 2029, eight billion people are waiting for a single line of text.",
 "Three years earlier, it began with a voice in a kitchen. It came to seven people, each carrying something they had buried. What it asked of them would end in a vote for the whole of humanity."),
('the-new-homeland','The New Homeland','A Novel','B0HS6Y1YN1','81yK6+i7TPL','Science fiction','novel',
 "The body he left behind was not as empty as they promised.",
 "Adrian Cole’s company can send a human mind 4.24 light-years in an instant, into a body grown and waiting on Proxima b. Victor Bennett is the first to go. What arrives, and what stays behind, is the question no one wanted to ask."),
('the-flower-seller','The Flower Seller','A Novel','B0HRS8PZGL','61JGTwVQFSL','Southern psychological thriller','novel',
 "Everyone loves Jasmine Hope. Then someone shoots her.",
 "At eighteen she has a tiny flower shop on Jones Street and a smile that makes all of Savannah want to protect her. But the threads lead to a mansion on Monterey Square, a portrait hidden for eighteen years, and a family that has been lying since the day she was born."),
('decoded','DECODED','A Romantic Suspense Novel','B0HRCK76SG','81xbIR+-UIL','Romantic suspense','novel',
 "Some things are not meant to be controlled. Only understood.",
 "Julian Vega has a system for every first date: every word, every pause, decoded by his best friend Maria, who turned charm into a science. It works perfectly. Until it doesn’t."),
('i-wont-leave-you','I Won’t Leave You','A Novel of Obsession, Betrayal, and the Cost of Love','B0HQX2JSBQ','91cu3xgFtyL','Thriller','novel',
 "The rain had been falling for three days. Then she found the discrepancy that proved her government was lying.",
 "When intelligence analyst Elizabeth Ward receives a cold official notice about her partner, she refuses to accept it, and starts pulling at a thread that powerful people need to stay buried."),
('kings-of-the-underworld','Kings of the Underworld','The Seven Keepers, Book 1: The Awakening','B0H1G4KB21','91vPvkoPYaL','Fantasy adventure','novel',
 "Seven strangers. Seven stones. One contract signed a thousand years ago.",
 "A New York journalist, a lone diver off Valencia, and five others who have never met are about to learn that the contract binds them, and that the underworld has been waiting."),
('the-ants-talisman','The Ants Talisman','Book I: The Gift','B0H12Q87HK','81tmvo9pj7L','Fantasy','novel',
 "Some gifts build empires. Others destroy them. This one does both.",
 "At forty-two, Donald Johnson has lost his family business, his marriage and his reason to live. Then he is given something small, strange and impossibly powerful."),
('polisario','Polisario','A Novel Based on Historical Events','B0H1KDV6S4','81ib4bSmtSL','Historical fiction','novel',
 "They didn’t steal the land. They stole the spring.",
 "Spring 1985, the Tindouf desert. Seven-year-old Said celebrates a feast with his family on the last day of joy they will know for years. A novel of the camps, and of a childhood taken.",
 ('Also in Spanish','B0GZSL23V8')),
('seven-buttons','Seven Buttons','The Art of Reclaiming Your Soul in 70 Days','B0GX33SRJY','71jUrp58ahL','Novel · personal growth','other',
 "Control is a choice. But are you ready for the price?",
 "Mark has lived eleven years as a shadow: a husband who has lost his voice, a target at work. Seventy days, seven buttons, and one chance to become someone he recognizes."),
('the-rich-husband-and-the-poor-husband','The Rich Husband and the Poor Husband','A Duality Study on Marriage, Wealth, and Emotional Poverty','B0GXKC4DYS','81YjcQ4weyL','Novel in stories · marriage','other',
 "This book will not help you. There are no lessons here.",
 "Kids don\u2019t remember how much money their parents made. They remember whether dinner was loud or silent. Ten couples, from a fifteen-million-dollar house where nobody laughs to a pizza place where one marriage finds its way, and the children watching all of them. A novel in ten stories about the other inheritance: not what parents earn, but how they treat each other."),
('the-rules-of-nostradamus','The Rules of Nostradamus','The Book of Rules and Symbols in the Prophecies','B0HQG49L5C','911oB4z+XEL','History & mystery','other',
 "What if the greatest mystery of Nostradamus was never about predicting the future?",
 "An exploration of the rules and symbols hidden in the prophecies of the famous French seer, and what they say about the forces that shape history."),
('the-real-rules-for-building-your-first-million','The Real Rules for Building Your First Million','No Plans. No Stories.','B0H1JMQYCL','617XQh0+HML','Business','other',
 "Stop looking for shortcuts. Start building capital.",
 "No motivational fluff and no overnight promises: the practical rules for building real capital, one decision at a time."),
('the-one-person-ai-company','The One-Person “AI” Company','','B0H68K8SMB','81n3atshIaL','Business & technology','other',
 "One person. A team of AI agents. A real company.",
 "How entrepreneurs can use AI agents, automation and intelligent workflows to do the work once handled by entire departments."),
]
def e(s): return html.escape(s, quote=True)
FORM='<form class="signup" action="https://app.kit.com/forms/10266554/subscriptions" method="post" onsubmit="return evSub(this)"><input type="email" name="email_address" placeholder="Your email address" required aria-label="Email address"><button class="btn" type="submit">Send me the free story</button><p class="fine">Free. No spam. Unsubscribe any time.</p><p class="ok" hidden>Almost there! Check your inbox and click the confirmation link to get your story.</p></form>'
JS="<script>function evSub(f){var b=f.querySelector('button');b.disabled=true;fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}}).then(function(r){if(!r.ok)throw 0;f.querySelector('.ok').hidden=false;f.querySelector('input').hidden=true;b.hidden=true;}).catch(function(){f.onsubmit=null;f.submit();});return false;}</script>"
CSS=open('tools/style.css').read()
OG_DEFAULT=SITE+'/og-default.jpg'
def page(title, desc, body, path, img=OG_DEFAULT, depth=0):
    pre='../'*depth
    nav=f'''<header class="top"><a class="brand" href="{pre or './'}">Elias Vance</a><nav><a href="{pre}#novels">Novels</a><a href="{pre}#other">Novels with a lesson</a><a href="{pre}#about">About</a><a href="{pre}free-story/">Free story</a></nav></header>'''
    foot=f'''<footer><p>&copy; 2026 Elias Vance</p><p class="links">{' '.join(f'<a href="{u}" rel="me noopener" target="_blank">{n}</a>' for n,u in LINKS)}</p></footer>'''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{img}"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}style.css"><link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>📖</text></svg>">
</head><body>{nav}{body}{foot}<script defer src="/_vercel/insights/script.js"></script></body></html>'''
def card(b):
    slug,t,sub,asin,img,genre=b[:6]
    return f'''<a class="card" href="books/{slug}/"><img loading="lazy" src="{IMG(img,500)}" alt="{e(t)} by Elias Vance, book cover"><span class="genre">{e(genre)}</span><h3>{e(t)}</h3><p>{e(b[7])}</p></a>'''
novels=[b for b in B if b[6]=='novel']; other=[b for b in B if b[6]=='other']
feat=B[0]
schema={"@context":"https://schema.org","@type":"Person","name":"Elias Vance","url":SITE,"image":PHOTO,"jobTitle":"Novelist","sameAs":[u for _,u in LINKS]}
body=f'''<section class="hero"><div class="hero-in"><div class="hero-txt"><p class="eyebrow">Novelist</p><h1>Stories where ordinary lives collide with history, power, and the people we thought we knew.</h1>
<p class="lede">{len(B)} books across historical fiction, thrillers, romantic suspense and the near future.</p><p><a class="btn" href="#novels">Explore the novels</a> <a class="btn ghost" href="{AMZ_AUTHOR}" target="_blank" rel="noopener">Follow on Amazon</a></p></div>
<a class="hero-book" href="books/{feat[0]}/"><img src="{IMG(feat[4],800)}" alt="{e(feat[1])} by Elias Vance"><span>Featured: {e(feat[1])}</span></a></div></section>
<section class="wrap strip"><div class="strip-in"><img src="gift/come-home-7k2q/come_home_cover.jpg" alt="Come Home, a free Eva Braun story"><div><strong>Free story: <em>Come Home</em></strong><p>Munich, May 1945. Eva Braun’s sister waits for news from Berlin. Yours free when you join my readers’ list.</p>{FORM}</div></div></section>
<section id="novels" class="wrap"><h2>Novels</h2><div class="grid">{''.join(card(b) for b in novels)}</div></section>
<section id="other" class="wrap"><h2>Novels with a lesson</h2><p class="sublede">Stories that carry a method inside them: you follow the characters, and come away with tools for your own life.</p><div class="grid">{''.join(card(b) for b in other)}</div></section>
<section id="about" class="about wrap"><img src="{PHOTO}" alt="Elias Vance, author photo"><div><h2>About Elias</h2>
<p>Elias Vance writes novels about the moments when ordinary lives collide with history, power, and the people we thought we knew.</p>
<p>His books range from historical fiction (<em>Eva Braun</em>, <em>Emily</em>, <em>Tamara House</em>, <em>My Beloved Criminal</em>, <em>Polisario</em>) and near-future thrillers (<em>2030</em>, <em>The New Homeland</em>) to crime and psychological suspense (<em>The Scorpion Never Disguises Itself</em>, <em>The Confession</em>, <em>A Letter from a Stranger</em>, <em>The Flower Seller</em>) and love stories told across decades (<em>We Regret the Delay</em>). Whatever the setting, his stories return to the same questions: what we owe the people we love, and what we are willing to hide from them.</p></div></section>
<section id="follow" class="follow"><div class="wrap gift"><img src="gift/come-home-7k2q/come_home_cover.jpg" alt="Come Home, a free Eva Braun story"><div><h2>Get a free story</h2><p><em>Come Home</em>: Munich, May 1945. Eva Braun’s sister waits for news from Berlin. A short story you won’t find anywhere else, free when you join my readers’ list. You’ll also hear first about new novels and sales.</p>{FORM}</div></div><div class="wrap"><p style="margin-top:36px">Or follow Elias here:</p>
<p class="pills">{''.join(f'<a href="{u}" target="_blank" rel="me noopener">{n}</a>' for n,u in LINKS)}</p></div></section>
<script type="application/ld+json">{json.dumps(schema)}</script>{JS}'''
os.makedirs(OUT,exist_ok=True)
open(f'{OUT}/index.html','w').write(page('Elias Vance – Novelist | Official Website','Official website of novelist Elias Vance: historical fiction, psychological thrillers, romantic suspense and near-future novels. Eva Braun, 2030, A Letter from a Stranger and more.',body,'/'))
open(f'{OUT}/style.css','w').write(CSS)
urls=['/']
for b in B:
    slug,t,sub,asin,img,genre,cat,hook,blurb=b[:9]; extra=b[9] if len(b)>9 else None
    full=f'{t}: {sub}' if sub else t
    ex=f'<p class="also">{extra[0]}: <a href="https://www.amazon.com/dp/{extra[1]}" target="_blank" rel="noopener">Amazon</a></p>' if extra else ''
    others=[x for x in (novels if cat=='novel' else other) if x[0]!=slug][:4]
    sch={"@context":"https://schema.org","@type":"Book","name":full,"author":{"@type":"Person","name":"Elias Vance","url":SITE},"image":IMG(img,1000),"genre":genre,"url":f"{SITE}/books/{slug}/","workExample":{"@type":"Book","bookFormat":"https://schema.org/EBook","identifier":asin}}
    body=f'''<article class="book wrap"><div class="cover"><img src="{IMG(img,1000)}" alt="{e(t)} by Elias Vance, book cover"></div><div class="info">
<span class="genre">{e(genre)}</span><h1>{e(t)}</h1>{f'<p class="sub">{e(sub)}</p>' if sub else ''}<p class="hook">{e(hook)}</p><p>{e(blurb)}</p>
<p><a class="btn" href="https://www.amazon.com/dp/{asin}" target="_blank" rel="noopener">Read on Kindle</a> <span class="note">Free with Kindle Unlimited. Other formats on Amazon.</span></p>{ex}
<div class="mini-gift"><strong>Free story:</strong> join my readers\u2019 list and get <em>Come Home</em>, an Eva Braun story. {FORM}</div><p class="intl">Amazon in your country: {' '.join(f'<a href="https://www.amazon.{d}/dp/{asin}" target="_blank" rel="noopener">{d.upper()}</a>' for d in ['co.uk','de','fr','es','it','ca','com.au'])}</p></div></article>
<section class="wrap more"><h2>More by Elias Vance</h2><div class="grid">{''.join(card(x).replace('href="books/','href="../') for x in others)}</div></section>
<script type="application/ld+json">{json.dumps(sch)}</script>{JS}'''
    os.makedirs(f'{OUT}/books/{slug}',exist_ok=True)
    open(f'{OUT}/books/{slug}/index.html','w').write(page(f'{full} – Elias Vance',f'{hook} {blurb}'[:300],body,f'/books/{slug}/',IMG(img,1000),depth=2))
    urls.append(f'/books/{slug}/')
os.makedirs(f'{OUT}/free-story',exist_ok=True)
fb=f'''<article class="book wrap"><div class="cover"><img src="../gift/come-home-7k2q/come_home_cover.jpg" alt="Come Home, a free Eva Braun story by Elias Vance"></div><div class="info"><span class="genre">Free short story</span><h1>Come Home</h1><p class="sub">An Eva Braun Story</p><p class="hook">Munich, May 1945. The radio says it is over. Gretl is still waiting for her sister.</p><p>Eva Braun never came home. But her sister never stopped asking her to. A quiet, haunting companion to <a href="../books/eva-braun/">Eva Braun: The Beauty and the Beast</a>, free when you join my readers\u2019 list.</p>{FORM}</div></article>{JS}'''
open(f'{OUT}/free-story/index.html','w').write(page('Come Home: a free Eva Braun story \u2013 Elias Vance','Get Come Home, a free short story about Eva Braun\u2019s sister in Munich, May 1945, when you join Elias Vance\u2019s readers\u2019 list.',fb,'/free-story/',img=SITE+'/come-home-cover.jpg',depth=1))
urls.append('/free-story/')
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in urls)+'</urlset>')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nDisallow: /gift/\nSitemap: {SITE}/sitemap.xml\n')
open(f'{OUT}/404.html','w').write(page('Page not found – Elias Vance','Page not found','<section class="wrap" style="padding:120px 0"><h1>That page has gone missing.</h1><p><a class="btn" href="/">Back to the books</a></p></section>','/404'))
print(len(urls))
