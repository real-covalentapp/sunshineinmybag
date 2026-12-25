"""Builds the static pages in site/. Run: python tools/build.py"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://sunshineinmybag.org"
DONATE = "https://givebutter.com/WPSPxJ"
HEELLIFE = "https://heellife.unc.edu/organization/sunshineinmybag"
STORY = "https://spectrumlocalnews.com/nc/triangle-sandhills/news/2022/08/11/teenager-spreads-sunshine-to-cancer-patients-in-north-carolina-"
FONTS = "https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;1,400&amp;family=Libre+Franklin:wght@400;600&amp;display=swap"
INSTAGRAM = "https://www.instagram.com/sunshineinmybagnonprofit/"

NAV = [("", "Home"), ("about/", "About"), ("join-our-club/", "Our Club"), ("board/", "Board"),
       ("recognition/", "Recognition"), ("contact/", "Contact")]

IG = (f'<a class="ig" href="{INSTAGRAM}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true">'
      '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".6"/></svg>'
      '@sunshineinmybagnonprofit</a>')


LINE = '<svg class="line" viewBox="0 0 300 18" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M4 12c34-9 58 4 94-2s62-7 96-1 68 2 102-4"/></svg>'

# The logo mark, split so care-package items can drop between the sun and the front of the bag
SUN = ('<g class="sun"><path d="M62 92C62 66 79 51 101 52c22 0 38 17 37 40z" fill="#F6C453"/>'
       '<g class="sunrays" fill="none" stroke="#F6C453" stroke-width="6.5" stroke-linecap="round"><path d="M100 38c1-7 0-13 1-20"/>'
       '<path d="M71 47c-4-5-7-11-12-15"/><path d="M130 46c4-6 7-10 12-16"/>'
       '<path d="M52 70c-6-2-12-5-18-6"/><path d="M149 68c6-3 11-4 18-7"/></g></g>')
BAG = ('<g stroke-linecap="round" stroke-linejoin="round"><path class="body" d="M45 91c36-3 75-2 111-1 3 0 5 2 4 6-3 27-6 53-10 79-1 6-4 9-10 9-27 2-53 2-80 0-6 0-9-3-10-9-4-26-7-53-9-78 0-4 1-6 4-6z" fill="#F8BFD0"/>'
       '<g class="ink" fill="none" stroke="#3D1228" stroke-width="4.5"><path d="M44 92c37-4 77-1 113-2 4 0 5 3 4 7-3 27-6 52-10 78-1 7-5 10-11 10-26 1-54 2-79 0-6 0-10-3-11-10-4-25-7-52-9-77 0-4 0-6 3-6z"/>'
       '<path d="M73 112c-3-24 4-42 14-42 9 0 14 13 13 22"/><path d="M108 91c1-12 7-22 14-21 10 1 13 20 9 42"/></g>'
       '<path class="love" d="M101 164c-11-8-23-17-22-28 1-12 16-14 22-3 7-11 23-8 22 4-1 11-11 19-22 27z" fill="#A8195A"/></g>')


# What search engines read about us
ORG = json.dumps({
    "@context": "https://schema.org", "@type": "NGO", "name": "Sunshine in My Bag", "url": DOMAIN + "/",
    "logo": DOMAIN + "/assets/icon.png", "image": DOMAIN + "/assets/img/share.jpg", "foundingDate": "2020",
    "description": "Care packages for women going through chemotherapy, delivered free of charge to patients at Duke and UNC hospitals.",
    "founder": {"@type": "Person", "name": "Riya Shah"}, "email": "info@sunshineinmybag.org",
    "address": {"@type": "PostalAddress", "addressLocality": "Chapel Hill", "addressRegion": "NC", "addressCountry": "US"},
    "sameAs": [INSTAGRAM, HEELLIFE], "potentialAction": {"@type": "DonateAction", "target": DONATE}})

# Photo sizes, so the page keeps their space while they load
SIZES = {"making-cards": (1024, 763), "with-bag": (440, 403), "groupme-qr": (600, 600), "club-table": (1000, 750),
         "wake-forest": (728, 514), "delivery": (908, 881)}


def asset(name):
    """Adds a content hash so browsers fetch the file again whenever it changes."""
    return f"assets/{name}?v={hashlib.md5((ROOT / 'assets' / name).read_bytes()).hexdigest()[:8]}"


def bag(cls, parts):
    return f'<svg class="{cls}" viewBox="0 0 200 200" aria-hidden="true">{parts}</svg>'


def page(path, title, desc, body):
    r = "../" * path.count("/")
    home_href = r or "./"

    def items(mark):
        return "".join(f'<li><a href="{r + h if h else home_href}"{" aria-current=page" if mark and h == path else ""}>{n}</a></li>'
                       for h, n in NAV)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}/{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{DOMAIN}/{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sunshine in My Bag">
<meta property="og:image" content="{DOMAIN}/assets/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Sunshine in My Bag members at a club fair table with gift bags">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3D1228">
<link rel="icon" href="{r}assets/logo-mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}assets/icon.png">
<link rel="preload" href="{r}assets/fonts/MinionDisplay-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{FONTS}"></noscript>
<script type="application/ld+json">{ORG}</script>
<link rel="stylesheet" href="{r}{asset("style.css")}">
<script src="{r}{asset("site.js")}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<p class="ribbon">A UNC registered organization and 501(a) nonprofit</p>
<header class="top">
  <div class="top-row">
    <a class="brand" href="{home_href}"><img src="{r}assets/logo.svg" alt="Sunshine in My Bag"></a>
    <nav id="nav" aria-label="Main"><ul>{items(True)}</ul></nav>
    <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <a class="top-donate" href="{DONATE}">Donate</a>
  </div>
</header>
<main id="main">
{body.replace("{r}", r)}
<section class="give">
  <div class="wrap">
    <div><h2>Help us fill the next bag</h2><p>Patients never pay for a care package. Donations make that possible.</p></div>
    <a class="btn light" href="{DONATE}">Donate today</a>
  </div>
</section>
</main>
<footer>
  <div class="wrap foot">
    <div><img src="{r}assets/logo-mark.svg" alt="" width="84" height="84"><p class="foot-name">Sunshine in My Bag</p><p>Chapel Hill, NC</p><p>{IG}</p></div>
    <div><h2>Navigation</h2><ul>{items(False)}<li><a href="{DONATE}">Donate</a></li></ul></div>
    <div><h2>Contact</h2>
      <p><a href="mailto:info@sunshineinmybag.org">info@sunshineinmybag.org</a></p>
      <p>UNC club questions:<br><a href="mailto:riya.shah@unc.edu">riya.shah@unc.edu</a></p></div>
  </div>
  <p class="legal">&copy; 2021 Sunshine in My Bag. All rights reserved.</p>
</footer>
</body>
</html>
"""
    out = ROOT / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8", newline="\n")


def photo(name, alt, cls="", cap="", lazy=True):
    cap = f"<figcaption>{cap}</figcaption>" if cap else ""
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    w, h = SIZES[name]
    return f'<figure class="photo {cls}"><img src="{{r}}assets/img/{name}.webp" width="{w}" height="{h}" alt="{alt}"{load}>{cap}</figure>'


def head(title, lead="", cls=""):
    lead = f"<p>{lead}</p>" if lead else ""
    return f"""<section class="page-head {cls}"><div class="wrap"><h1>{title}</h1>{LINE}{lead}</div></section>"""


# ---------------------------------------------------------------- Home
ITEMS = [
    ("Scarf", '<path d="M54 48l20 2 7 32-21 5z" fill="#F08CAE"/><path d="M58 62l19-3M61 74l18-4M63 87l1 8M70 86l1 8M77 84l2 8" fill="none"/><path d="M20 34c14-17 46-18 60-1 5 9 0 17-9 20-14 5-28 5-42 0-9-3-13-11-9-19z" fill="#F8BFD0"/><path d="M34 36c10-6 22-6 32 0" fill="none"/>'),
    ("Socks", '<path d="M52 10h27v36c0 7 3 11 9 15 9 6 7 20-4 20H66c-10 0-14-7-14-18z" fill="#F6C453"/><path d="M22 18h27v36c0 7 3 11 9 15 9 6 7 20-4 20H36c-10 0-14-7-14-18z" fill="#F8BFD0"/><path d="M22 30h27M22 38h27M46 89c-2-9 5-16 13-18" fill="none"/>'),
    ("Sour candy", '<path d="M31 50L8 32c5 12 5 24 0 36zM69 50l23-18c-5 12-5 24 0 36z" fill="#F8BFD0"/><circle cx="50" cy="50" r="23" fill="#F6C453"/><path d="M50 50c2-7 12-4 10 4-3 10-20 8-21-4-1-13 14-19 24-12" fill="none"/>'),
    ("Beanie", '<circle cx="50" cy="17" r="10" fill="#F6C453"/><path d="M18 66c0-27 14-41 32-41s32 14 32 41z" fill="#A8195A"/><path d="M15 63c23-3 47-3 70 0 4 0 5 3 5 6v11c0 4-2 6-5 6-23 2-47 2-70 0-3 0-5-2-5-6V69c0-3 1-6 5-6z" fill="#F8BFD0"/><path d="M27 64v21M42 63v23M58 63v23M73 64v21" fill="none"/>'),
    ("Journal", '<path d="M26 12c17-2 34-2 51 0 4 0 6 2 6 6v64c0 4-2 6-6 6-17 1-34 1-51 0-4 0-6-2-6-6V18c0-4 2-6 6-6z" fill="#F08CAE"/><path d="M33 12v76" fill="none"/><path d="M43 28h30v18H43z" fill="#FFF9F6"/><path d="M63 88v9l5-4 5 4v-9z" fill="#F6C453"/>'),
    ("Chapstick", '<path d="M36 44h28v42c0 3-2 5-5 5H41c-3 0-5-2-5-5z" fill="#A8195A"/><path d="M33 42h34v14H33z" fill="#FFF9F6"/><path d="M39 42V24c5-9 13-13 22-13v31z" fill="#F08CAE"/>'),
    ("Puzzle", '<path d="M18 34h19c-6-13 4-20 11-20s17 7 11 20h19v18c13-6 20 3 20 10s-7 16-20 10v18H18z" transform="translate(-6 0)" fill="#F6C453"/>'),
    ("Paint by number", '<path d="M50 14c24 0 40 15 40 34 0 12-9 17-19 16-8-1-13 3-11 10 2 8-2 13-10 13-23 0-40-16-40-37s17-36 40-36z" fill="#FFF9F6"/><circle cx="33" cy="38" r="7" fill="#A8195A"/><circle cx="56" cy="31" r="7" fill="#F6C453"/><circle cx="74" cy="45" r="6" fill="#F08CAE"/><circle cx="32" cy="61" r="7" fill="#F8BFD0"/>'),
]
# the items wait in a row beside the logo, then hop in from nearest to farthest
things = "".join(
    f'<li style="--i:{i}"><svg viewBox="0 0 100 100" role="img" aria-label="{n}" stroke="#3D1228" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{art}</svg></li>'
    for i, (n, art) in enumerate(ITEMS))

home = f"""<section class="hero">
  <div class="hero-text">
    <div class="mark">
      {bag("mark-back", SUN)}
      <ul class="things" aria-label="What goes in the bag">{things}</ul>
      {bag("mark-front", BAG)}
    </div>
    <h1>Care packages for women going through chemotherapy</h1>
    <p>Sunshine in My Bag is a nonprofit run by students at UNC-Chapel Hill. We deliver to patients at Duke and UNC hospitals, free of charge.</p>
    <div class="actions"><a class="btn" href="{DONATE}">Donate today</a><a href="#work">See how it works</a></div>
  </div>
  <div class="hero-photo"><img src="assets/img/delivery.webp" alt="A Sunshine in My Bag volunteer beside a chemotherapy patient, who smiles from her hospital bed with a floral gift bag" fetchpriority="high"></div>
</section>
<section class="impact">
  <div class="wrap">
    <h2><strong>1,000+</strong> care packages delivered to women undergoing chemotherapy across Duke and UNC hospitals</h2>
    <ul>
      <li><b>2020</b><span>The year we became a registered nonprofit</span></li>
      <li><b>100+</b><span>Chemotherapy patients surveyed about what they need</span></li>
      <li><b>80+</b><span>Students in our UNC-Chapel Hill club</span></li>
    </ul>
  </div>
</section>
<section class="wrap work" id="work">
  <h2>How a bag reaches a patient</h2>{LINE}
  <div class="work-grid">
    <ul class="steps">
      <li><h3>We ask patients what they need</h3><p>Over 100 women in chemotherapy have answered our surveys. Their requests decide what goes in the bag.</p></li>
      <li><h3>We put the packages together</h3><p>We assemble each package from the items patients asked for. Club members also make cards by hand.</p></li>
      <li><h3>We deliver to the hospital</h3><p>The bags go to local hospitals, and patients receive them free of charge.</p></li>
    </ul>
    {photo("making-cards", "Club members around a table holding up handmade cards", cap="Club members with the cards they made.")}
  </div>
</section>
<section class="inside">
  <div class="wrap">
    {photo("with-bag", "A woman in a treatment chair holding her care package", cap="A patient with her care package.")}
    <div>
      <h2>What patients asked for</h2>{LINE}
      <dl>
        <div><dt>Journals</dt><dd>To keep track of medication</dd></div>
        <div><dt>Socks</dt><dd>For cold hospital floors</dd></div>
        <div><dt>Puzzles, fidget toys and paint-by-number kits</dt><dd>To pass the time</dd></div>
        <div><dt>Chapstick and more</dt><dd>For everyday comfort</dd></div>
      </dl>
    </div>
  </div>
</section>
<section class="wrap words">
  <blockquote>
    <p>&ldquo;I give chemotherapy patients care bags that will hopefully just brighten up their day.&rdquo;</p>
    <footer><b>Riya Shah, founder</b><span>Speaking to Spectrum News 1 in 2022. <a href="{STORY}">Watch the story</a></span></footer>
  </blockquote>
</section>
<section class="wrap club">
  <p>We also have a club branch at UNC-Chapel Hill with over 80 students, and we have partnered with several corporations. <a href="join-our-club/">Join the club</a></p>
</section>"""
page("", "Sunshine in My Bag | Chapel Hill, NC", "Care packages for women going through chemotherapy, from students at UNC-Chapel Hill.", home)

# ---------------------------------------------------------------- About
about = head("Why Sunshine in My Bag?") + f"""
<section class="wrap split">
  <div class="prose">
    <p class="big">Over half of women undergoing chemotherapy struggle with self-confidence and body image. Many are also facing financial difficulties, or are busy juggling other responsibilities like employment, children or family obligations.</p>
    <p>We want women to feel cared for and appreciated during a difficult time in their lives. What better way to do that than a little bit of pampering?</p>
    <p>Sunshine in My Bag assembles care packages with items requested by over 100 chemotherapy patients through surveys, including journals for medication tracking, socks for cold hospital floors, chapstick, fidget toys, paint-by-number kits, puzzles and more. These bags are delivered to local hospitals free of charge.</p>
  </div>
  {photo("delivery", "A Sunshine in My Bag volunteer beside a chemotherapy patient, who smiles from her hospital bed with a floral gift bag", cap="A delivery to a patient in the hospital.", lazy=False)}
</section>"""
page("about/", "About | Sunshine in My Bag", "Why we make care packages for women going through chemotherapy.", about)

# ---------------------------------------------------------------- Our Club
join = head("Join our club", "We&rsquo;re a registered student organization at UNC-Chapel Hill.") + f"""
<section class="wrap split">
  <div class="prose">
    <p class="big">To hear about our next event, join our GroupMe and follow our HeelLife page.</p>
    <p>HeelLife is where we post event dates and times. If you have a UNC email, you can subscribe there to join our mailing list. The GroupMe is open to all prospective members!</p>
    <p>Want to join the board? Start by joining the club, and email <a href="mailto:riya.shah@unc.edu">riya.shah@unc.edu</a> with any questions.</p>
    <div class="join-row">
      {photo("groupme-qr", "QR code for the Sunshine in My Bag GroupMe", "qr", "Scan for our GroupMe")}
      <div><p><a class="btn" href="{HEELLIFE}">Visit our HeelLife page</a></p><p>Follow us on Instagram:<br>{IG}</p></div>
    </div>
  </div>
  {photo("club-table", "Three members at a club fair table with gift bags and a Sunshine in My Bag display board", cap="Our table at a club fair.")}
</section>"""
page("join-our-club/", "Our Club | Sunshine in My Bag", "Join the Sunshine in My Bag club at UNC-Chapel Hill.", join)

# ---------------------------------------------------------------- Board
TEAM = [
    ("Riya Shah", "CEO and Founder", [("Majors", "Business and Biology"), ("Year", "Sophomore"), ("Founder", "I started Sunshine in My Bag in 2020 and have been running it ever since!"), ("Fun facts", "I love Hot Cheetos, and my favorite show is Phineas and Ferb."), ("Motto", "&ldquo;At Sunshine in My Bag, we show women that we care!&rdquo;")]),
    ("Elizabeth Sajan", "Internal Manager", [("Major", "Biomedical Engineering"), ("Year", "Sophomore"), ("Fun facts", "I love to embroider and meet new people!"), ("Motto", "All experience is good experience.")]),
    ("Jerin Mathew", "Director of Events", [("Majors", "Biology and Psychology"), ("Year", "Sophomore"), ("Fun facts", "My favorite animal is the giraffe, I love a good iced vanilla latte, and I enjoy a good craft in my free time.")]),
    ("Prisha Gautam", "Treasurer", [("Major", "Data Science"), ("Year", "Sophomore"), ("Fun facts", "I love to travel and explore new places, and I have a cat!")]),
    ("Krish Shah", "Project Head", [("Major", "Business Administration"), ("Year", "Freshman"), ("Fun facts", "I love playing basketball and traveling, and I have a French bulldog."), ("Motto", "&ldquo;Hope is the most powerful force in the universe.&rdquo; (William H. McRaven)")]),
    ("Neha Srinivasan", "Board Member", [("Majors", "Biology and Psychology"), ("Year", "Sophomore"), ("Fun facts", "I love to watch horror movies and paint landscapes."), ("Motto", "Everything happens for a reason.")]),
    ("Shruti Bommareddy", "Board Member", [("Major", "Neuroscience"), ("Year", "Sophomore"), ("Fun facts", "I love to travel, baking is one of my favorite hobbies, and I enjoy crafting and DIY projects."), ("Motto", "Turn ideas into reality.")]),
    ("Amanda Essig", "Board Member", [("Majors", "Biostatistics and Math"), ("Year", "Junior"), ("Fun facts", "I have a cat named Carmelo, and I love sports."), ("Motto", "At the end of the day, it&rsquo;s night.")]),
]
people = bios = ""
for n, role, facts in TEAM:
    k = n.split()[0].lower()
    img = f'<img src="{{r}}assets/img/team-{k}.webp" alt="" width="408" height="510">'
    people += f'<li><button type="button" popovertarget="bio-{k}">{img}<b>{n}</b><span>{role}</span></button></li>'
    dl = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in facts)
    bios += (f'<div class="bio" id="bio-{k}" popover>{img}<div><h2>{n}</h2><p class="role">{role}</p><dl>{dl}</dl></div>'
             f'<button type="button" class="close" popovertarget="bio-{k}" popovertargetaction="hide" aria-label="Close">&times;</button></div>')

board = head("Our board", "Sunshine in My Bag is a 501(a) nonprofit and a registered student organization, run by UNC students. Select a photo to meet each of us.", "slim") + f"""
<section class="wrap">
  <ul class="people">{people}</ul>
  <p class="join-board">To join the board, go to the <a href="{{r}}join-our-club/">Our Club</a> tab.</p>
</section>
{bios}"""
page("board/", "Board | Sunshine in My Bag", "Meet the UNC students who run Sunshine in My Bag.", board)

# ---------------------------------------------------------------- Recognition
LOGOS = [("bbb.svg", "Better Business Bureau", "Spark Jr. awardee", ""),
         ("wakeforest.png", "Town of Wake Forest", "Parks and Recreation partner", "dark"),
         (None, "Amberly", "Residential organization partner", ""),
         ("unc.svg", "UNC-Chapel Hill", "Registered student organization", "")]


def logo(f, n, cap, c, copy=False):
    art = f'<img src="{{r}}assets/logos/{f}" alt="{n}">' if f else f'<span class="wordmark">{n}</span>'
    return f'<li{" aria-hidden=true" if copy else ""}><div class="logo {c}">{art}</div><p>{cap}</p></li>'


# the second set is a copy, so the bar can loop without a gap
logos = "".join(logo(*x, copy) for copy in (False, True) for x in LOGOS)

# Spectrum News feature. Save the file as site/assets/video/spectrum-news.mp4 (and captions as
# spectrum-news.vtt) and the page plays it here. Until then the picture links to the story.
POSTER = "https://s7d2.scene7.com/is/image/TWCNews/screen_shot_2022-08-11at104845am_08112022?wid=1250&amp;hei=703&amp;fit=crop,1"
VIDEO = ROOT / "assets/video/spectrum-news.mp4"
if VIDEO.exists():
    track = '<track kind="captions" srclang="en" label="English" src="{r}assets/video/spectrum-news.vtt" default>' if VIDEO.with_suffix(".vtt").exists() else ""
    player = f'<video controls preload="none" playsinline poster="{POSTER}"><source src="{{r}}assets/video/spectrum-news.mp4" type="video/mp4">{track}</video>'
    story_link = f'<a href="{STORY}">Read the story at Spectrum News</a>'
else:
    player = (f'<a class="watch" href="{STORY}"><img src="{POSTER}" width="1250" height="703" alt="Riya Shah hands a care package to a woman in a treatment chair">'
              '<span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg>Watch at Spectrum News</span></a>')
    story_link = ""

recognition = head("Recognition", cls="slim") + f"""
<section class="wrap feature">
  <figure>{player}<figcaption>Riya Shah delivers a care package. Photo: Heather Fordham, Spectrum News 1.</figcaption></figure>
  <div>
    <p>As seen on</p>
    <img class="spectrum" src="{{r}}assets/logos/spectrum.png" alt="Spectrum News">
    <h2>A ray of sunshine on their worst day, N.C. teen spreads hope to cancer patients</h2>
    <p>Spectrum News 1, August 11, 2022</p>
    {story_link}
  </div>
</section>
<section class="wrap split rec">
  {photo("wake-forest", "Members at a Town of Wake Forest tent with a Sunshine in My Bag display", cap="With the Town of Wake Forest.", lazy=False)}
  <div class="seen">
    <h2 id="partners">Recognized by and partnered with</h2>{LINE}
    <div class="bar" tabindex="0" role="region" aria-labelledby="partners"><ul class="track">{logos}</ul></div>
    <button class="pause" type="button">Pause</button>
  </div>
</section>"""
page("recognition/", "Recognition | Sunshine in My Bag", "Awards, partners and press for Sunshine in My Bag.", recognition)

# ---------------------------------------------------------------- Contact
contact = head("Contact us", "We&rsquo;d love to hear from you! Email us with any questions.") + f"""
<section class="wrap emails">
  <h2>General and business</h2>
  <p><a href="mailto:team@sunshineinmybag.org">team@sunshineinmybag.org</a></p>
  <h2>UNC student club</h2>
  <p><a href="mailto:riya.shah@unc.edu">riya.shah@unc.edu</a></p>
  <p class="follow">Follow us on Instagram: {IG}</p>
</section>"""
page("contact/", "Contact | Sunshine in My Bag", "Email Sunshine in My Bag.", contact)

urls = "".join(f"<url><loc>{DOMAIN}/{h}</loc></url>" for h, _ in NAV)
(ROOT / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
    encoding="utf-8", newline="\n")
