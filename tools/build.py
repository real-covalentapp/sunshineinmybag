"""Builds the static pages in site/. Run: python tools/build.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://sunshineinmybag.org"
DONATE = "https://givebutter.com/WPSPxJ"
HEELLIFE = "https://heellife.unc.edu/organization/sunshineinmybag"
INSTAGRAM = "https://www.instagram.com/sunshineinmybagnonprofit/"

NAV = [("", "Home"), ("about/", "About"), ("join-our-club/", "Our Club"), ("board/", "Board"),
       ("recognition/", "Recognition"), ("contact/", "Contact")]

IG = (f'<a class="ig" href="{INSTAGRAM}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true">'
      '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".6"/></svg>'
      '@sunshineinmybagnonprofit</a>')
HEART = '<svg class="heart" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21C5 16 2 12 2 8c0-6 8-7 10-2 2-5 10-4 10 2 0 4-3 8-10 13z"/></svg>'
SQUIGGLE = '<svg class="squiggle" viewBox="0 0 300 18" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M4 12c34-9 58 4 94-2s62-7 96-1 68 2 102-4"/></svg>'
SPARK = '<svg class="spark" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0c1 7 4 11 12 12-8 1-11 5-12 12-1-7-4-11-12-12C8 11 11 7 12 0z"/></svg>'

# The logo mark, split so care-package items can drop between the sun and the front of the bag
SUN = ('<g class="sun"><path d="M62 92C62 66 79 51 101 52c22 0 38 17 37 40z" fill="#F6C453"/>'
       '<g class="sunrays" fill="none" stroke="#F6C453" stroke-width="6.5" stroke-linecap="round"><path pathLength="1" d="M100 38c1-7 0-13 1-20"/>'
       '<path pathLength="1" d="M71 47c-4-5-7-11-12-15"/><path pathLength="1" d="M130 46c4-6 7-10 12-16"/>'
       '<path pathLength="1" d="M52 70c-6-2-12-5-18-6"/><path pathLength="1" d="M149 68c6-3 11-4 18-7"/></g></g>')
BAG = ('<g stroke-linecap="round" stroke-linejoin="round"><path class="body" d="M45 91c36-3 75-2 111-1 3 0 5 2 4 6-3 27-6 53-10 79-1 6-4 9-10 9-27 2-53 2-80 0-6 0-9-3-10-9-4-26-7-53-9-78 0-4 1-6 4-6z" fill="#F8BFD0"/>'
       '<g class="ink" fill="none" stroke="#3D1228" stroke-width="4.5"><path pathLength="1" d="M44 92c37-4 77-1 113-2 4 0 5 3 4 7-3 27-6 52-10 78-1 7-5 10-11 10-26 1-54 2-79 0-6 0-10-3-11-10-4-25-7-52-9-77 0-4 0-6 3-6z"/>'
       '<path pathLength="1" d="M73 112c-3-24 4-42 14-42 9 0 14 13 13 22"/><path pathLength="1" d="M108 91c1-12 7-22 14-21 10 1 13 20 9 42"/></g>'
       '<path class="love" d="M101 164c-11-8-23-17-22-28 1-12 16-14 22-3 7-11 23-8 22 4-1 11-11 19-22 27z" fill="#A8195A"/></g>')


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
<meta property="og:image" content="{DOMAIN}/assets/img/club-table.webp">
<link rel="icon" href="{r}assets/logo-mark.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;1,400&family=Libre+Franklin:wght@400;600&display=swap">
<link rel="stylesheet" href="{r}assets/style.css">
<script src="{r}assets/site.js" defer></script>
</head>
<body>
<div class="progress" aria-hidden="true"></div>
<a class="skip" href="#main">Skip to main content</a>
<p class="ribbon">A UNC registered organization and 501(a) nonprofit</p>
<header class="top">
  <div class="top-row">
    <a class="brand" href="{home_href}"><img src="{r}assets/logo.svg" alt="Sunshine in My Bag"></a>
    <nav id="nav" aria-label="Main"><ul>{items(True)}</ul></nav>
    <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <a class="btn" href="{DONATE}">{HEART}Donate</a>
  </div>
  <div class="awning" aria-hidden="true"><i></i></div>
</header>
<main id="main">
{body.replace("{r}", r)}
</main>
<button class="motion" type="button" aria-pressed="false">Pause motion</button>
<footer>
  <div class="wrap foot">
    <div><img src="{r}assets/logo-mark.svg" alt="" width="84" height="84"><p class="foot-name">Sunshine in My Bag</p><p>Chapel Hill, NC</p><p>{IG}</p></div>
    <div><h2>Navigation</h2><ul>{items(False)}</ul></div>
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
    return f'<figure class="frame {cls}"><img src="{{r}}assets/img/{name}.webp" alt="{alt}"{load}>{cap}</figure>'


def head(title, lead="", cls=""):
    lead = f'<p class="lead">{lead}</p>' if lead else ""
    return f"""<section class="page-head {cls}">
  <canvas class="petals" aria-hidden="true"></canvas>
  <div class="wrap"><h1>{title}</h1>{SQUIGGLE}{lead}</div>
</section>"""


# ---------------------------------------------------------------- Home
ITEMS = [
    ("Scarf", '<path d="M54 48l20 2 7 32-21 5z" fill="#F08CAE"/><path d="M58 62l19-3M61 74l18-4M63 87l1 8M70 86l1 8M77 84l2 8" fill="none"/><path d="M20 34c14-17 46-18 60-1 5 9 0 17-9 20-14 5-28 5-42 0-9-3-13-11-9-19z" fill="#F8BFD0"/><path d="M34 36c10-6 22-6 32 0" fill="none"/>'),
    ("Socks", '<path d="M52 10h27v36c0 7 3 11 9 15 9 6 7 20-4 20H66c-10 0-14-7-14-18z" fill="#F6C453"/><path d="M22 18h27v36c0 7 3 11 9 15 9 6 7 20-4 20H36c-10 0-14-7-14-18z" fill="#F8BFD0"/><path d="M22 30h27M22 38h27M46 89c-2-9 5-16 13-18" fill="none"/>'),
    ("Sour candy", '<path d="M31 50L8 32c5 12 5 24 0 36zM69 50l23-18c-5 12-5 24 0 36z" fill="#F8BFD0"/><circle cx="50" cy="50" r="23" fill="#F6C453"/><path d="M50 50c2-7 12-4 10 4-3 10-20 8-21-4-1-13 14-19 24-12" fill="none"/>'),
    ("Beanie", '<circle cx="50" cy="17" r="10" fill="#F6C453"/><path d="M18 66c0-27 14-41 32-41s32 14 32 41z" fill="#A8195A"/><path d="M15 63c23-3 47-3 70 0 4 0 5 3 5 6v11c0 4-2 6-5 6-23 2-47 2-70 0-3 0-5-2-5-6V69c0-3 1-6 5-6z" fill="#F8BFD0"/><path d="M27 64v21M42 63v23M58 63v23M73 64v21" fill="none"/>'),
    ("Journal", '<path d="M26 12c17-2 34-2 51 0 4 0 6 2 6 6v64c0 4-2 6-6 6-17 1-34 1-51 0-4 0-6-2-6-6V18c0-4 2-6 6-6z" fill="#F08CAE"/><path d="M33 12v76" fill="none"/><path d="M43 28h30v18H43z" fill="#FFF9F6"/><path d="M63 88v9l5-4 5 4v-9z" fill="#F6C453"/>'),
    ("Blanket", '<path d="M14 62h72c5 0 7 3 7 9s-2 10-7 10H14c-5 0-7-4-7-10s2-9 7-9z" fill="#F08CAE"/><path d="M17 42h66c5 0 7 4 7 10s-2 10-7 10H17c-5 0-7-4-7-10s2-10 7-10z" fill="#FFF9F6"/><path d="M20 23h60c5 0 7 3 7 9s-2 10-7 10H20c-5 0-7-4-7-10s2-9 7-9z" fill="#F8BFD0"/><path d="M26 32h34M24 52h26M22 71h36" fill="none"/>'),
    ("Skincare", '<path d="M34 28h32l6 9v44c0 5-3 8-8 8H36c-5 0-8-3-8-8V37z" fill="#FFF9F6"/><path d="M38 10h24v18H38z" fill="#F6C453"/><path d="M50 72c-7-5-13-10-12-16 1-7 10-7 12-1 3-6 12-5 12 2 0 6-6 10-12 15z" fill="#A8195A"/>'),
]
things = "".join(
    f'<li><svg viewBox="0 0 100 100" aria-hidden="true" stroke="#3D1228" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{art}</svg><span>{n}</span></li>'
    for n, art in ITEMS)

home = f"""<div class="pin"><section class="hero">
  <canvas class="petals" aria-hidden="true"></canvas>
  <div class="wrap hero-grid">
    <div class="collage">
      {photo("delivery", "A Sunshine in My Bag volunteer beside a chemotherapy patient, who smiles from her hospital bed with a floral gift bag", "f1", lazy=False)}
      {photo("with-bag", "A woman in a treatment chair holding her care package", "f2", lazy=False)}
    </div>
    <div class="hero-text">
      <div class="mark">
        {bag("mark-anim", SUN)}
        <ul class="things" aria-label="What goes in the bag">{things}</ul>
        {bag("mark-anim front", BAG)}
      </div>
      <h1>Sunshine in My Bag</h1>
      <p class="lead">Care packages for women going through chemotherapy</p>
      <a class="btn huge" href="{DONATE}">{HEART}Donate today</a>
      <p><a href="about/">About us</a></p>
    </div>
  </div>
</section></div>
<section class="give">
  <div class="wrap"><h2>Help us fill the next bag</h2><a class="btn huge" href="{DONATE}">{HEART}Donate today</a></div>
</section>
<section class="wrap links reveal">
  <p><a href="join-our-club/">Our Club</a> See our events and join the GroupMe</p>
  <p><a href="board/">Board</a> Meet the students who run it</p>
  <p><a href="recognition/">Recognition</a> Awards, partners and press</p>
</section>"""
page("", "Sunshine in My Bag | Chapel Hill, NC", "Care packages for women going through chemotherapy, from students at UNC-Chapel Hill.", home)

# ---------------------------------------------------------------- About
about = head("Why Sunshine in My Bag?") + f"""
<section class="wrap split reveal">
  <div class="prose">
    <p class="big">A scarf, a pair of socks, a journal, some sour candy. None of it treats cancer, but it can make a long day of chemo a little easier.</p>
    <p>That&rsquo;s what goes in our care packages, along with blankets, beanies, skincare and beauty essentials. Riya Shah started Sunshine in My Bag in 2020 and still runs it today with a board of UNC students.</p>
    <p>We also help women in treatment meet each other and swap stories.</p>
    <p>Every bag depends on donations and volunteers. Want to help us fill the next one?</p>
    <p><a class="btn huge" href="{DONATE}">{HEART}Donate today</a></p>
  </div>
  {photo("making-cards", "Club members around a table holding up handmade cards", "tilt-r")}
</section>"""
page("about/", "About | Sunshine in My Bag", "Why we make care packages for women going through chemotherapy.", about)

# ---------------------------------------------------------------- Our Club
join = head("Join our club", "We&rsquo;re a registered student organization at UNC-Chapel Hill.") + f"""
<section class="wrap split reveal">
  <div class="prose">
    <p class="big">To hear about our next event, join our GroupMe and follow our HeelLife page.</p>
    <p>HeelLife is where we post event dates and times. If you have a UNC email, you can subscribe there to join our mailing list. The GroupMe is open to all prospective members!</p>
    <p>Want to join the board? Start by joining the club, and email <a href="mailto:riya.shah@unc.edu">riya.shah@unc.edu</a> with any questions.</p>
    <div class="join-row">
      {photo("groupme-qr", "QR code for the Sunshine in My Bag GroupMe", "qr", "Scan for our GroupMe")}
      <div><p><a class="btn" href="{HEELLIFE}">Visit our HeelLife page</a></p><p>Follow us on Instagram:<br>{IG}</p></div>
    </div>
  </div>
  {photo("club-table", "Three members at a club fair table with gift bags and a Sunshine in My Bag display board", "tilt-r")}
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

board = head("Our board", "Sunshine in My Bag is a 501(c)(3) nonprofit and a registered student organization, run by UNC students. Select a photo to meet each of us.", "slim") + f"""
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


def logo(f, n, cap, c, hidden):
    art = f'<img src="{{r}}assets/logos/{f}" alt="{n}">' if f else f'<span class="wordmark">{n}</span>'
    return f'<li{" aria-hidden=true" if hidden else ""}><div class="logo {c}">{art}</div><p>{cap}</p></li>'


bar1 = "".join(logo(*x, i > 0) for i in range(4) for x in LOGOS)
WORDS = ["Better Business Bureau Spark Jr. Award", "Wake Forest Parks and Recreation", "Amberly Residential Organization", "Spectrum News"]
bar2 = "".join(f"<span>{w}</span>{SPARK}" for w in WORDS * 4)

recognition = head("Recognition", cls="slim") + f"""
<section class="wrap split rec">
  {photo("wake-forest", "Members at a Town of Wake Forest tent with a Sunshine in My Bag display", "tilt-l", lazy=False)}
  <div class="seen">
    <h2>As seen on</h2>
    <img class="spectrum" src="{{r}}assets/logos/spectrum.png" alt="Spectrum News">
    <h2>Recognized by and partnered with</h2>
    <div class="bar"><ul class="track">{bar1}</ul></div>
    <div class="bar ribbon-bar" aria-hidden="true"><div class="track back">{bar2}</div></div>
  </div>
</section>"""
page("recognition/", "Recognition | Sunshine in My Bag", "Awards, partners and press for Sunshine in My Bag.", recognition)

# ---------------------------------------------------------------- Contact
contact = head("Contact us", "We&rsquo;d love to hear from you! Email us with any questions.") + f"""
<section class="wrap emails reveal">
  <h2>General and business</h2>
  <p><a href="mailto:team@sunshineinmybag.org">team@sunshineinmybag.org</a></p>
  <h2>UNC student club</h2>
  <p><a href="mailto:riya.shah@unc.edu">riya.shah@unc.edu</a></p>
</section>
<p class="follow">Follow us on Instagram: {IG}</p>"""
page("contact/", "Contact | Sunshine in My Bag", "Email Sunshine in My Bag.", contact)

urls = "".join(f"<url><loc>{DOMAIN}/{h}</loc></url>" for h, _ in NAV)
(ROOT / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
    encoding="utf-8", newline="\n")
