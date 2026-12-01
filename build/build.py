#!/usr/bin/env python3
"""Generates the static HTML pages so the header, footer and metadata stay identical
across every page. Output: plain .html files (no build step needed to run the site)."""
import json, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://www.thenaturalclinicnz.co.nz"
NAME = "Natural Health Clinic Hawke's Bay"
PHONE_DISPLAY = "+64 210 423 258"
PHONE_TEL = "+64210423258"
EMAIL = "thenaturalclinic@hotmail.co.nz"
BOOK = "https://book.gettimely.com/?id=thenaturalclinic1"
MAPS_LINK = "https://maps.app.goo.gl/VtURQ83tb7Gzamv17"
MAPS_CID = "https://maps.google.com/?cid=3459040794723194856"
LAT, LNG = -39.4904386, 176.9132373
DIRECTIONS = f"https://www.google.com/maps/dir/?api=1&destination={LAT},{LNG}"
STREETVIEW = f"https://www.google.com/maps/@?api=1&map_action=pano&viewpoint={LAT},{LNG}"
MAP_EMBED = "https://www.google.com/maps?q=Natural+Health+Clinic+-+Hawkes+Bay,+1+Milton+Road,+Napier+4110,+New+Zealand&z=17&output=embed"
FACEBOOK = "https://www.facebook.com/thenaturalclinicgill"
INSTAGRAM = "https://www.instagram.com/natural_health_clinic_hb"

WIX = "https://static.wixstatic.com/media/"
def wix(mid, w=1200, name="photo.jpg"):
    return f'{WIX}{mid}/v1/fit/w_{w},h_{w},q_80/{name}', f'{WIX}{mid}'
GILL = wix("3aae29_4d013e65258744bf97b349e58f9963eb~mv2.jpeg", 900, "gill.jpeg")
CLINIC_A = wix("3aae29_01be31f4ee844024b921438b3fc8b518~mv2.jpg", 1000, "clinic-a.jpg")
CLINIC_B = wix("3aae29_edd1b448e6c94246860bed9434b77096~mv2.jpg", 1000, "clinic-b.jpg")

def un(pid, w=1200):
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=70"
IMG = {
    "plants": un("1517135399940-2855f5be7c4b", 1100),
    "acupuncture": un("1598555763574-dca77e10427e", 900),
    "cupping": un("1598555748505-ccca0d9b9f7b", 900),
    "massage": un("1519823551278-64ac92734fb1", 900),
    "reflexology": un("1700142360833-7ceb10b3f734", 900),
    "herbs": un("1545840716-c82e9eec6930", 1100),
    "veg": un("1532091710512-26fd3b2dcf16", 900),
    "tea": un("1514733670139-4d87a1941d55", 900),
    "mortar": un("1492552085122-36706c238263", 900),
    "hands": un("1740689580128-9173edce303f", 1100),
}

ICONS = {
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6"/>',
 "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
 "flask": '<path d="M9 3h6M10 3v6L4.5 18.5A2 2 0 0 0 6.2 21.5h11.6a2 2 0 0 0 1.7-3L14 9V3"/><path d="M7 15h10"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
 "compass": '<circle cx="12" cy="12" r="10"/><path d="m16.2 7.8-2.1 6.3-6.3 2.1 2.1-6.3z"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 "sprout": '<path d="M7 20h10M10 20c5.5-2.5.8-6.4 3-10"/><path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/><path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/>',
 "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5v15zM4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
 "street": '<circle cx="12" cy="5" r="2"/><path d="M10 22v-5l-2-2 1-6h6l1 6-2 2v5"/>',
 "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
 "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
}
def ic(name, cls=""):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{(" class=%s" % cls) if cls else ""}>{ICONS[name]}</svg>'

GOOGLE_G = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34.1 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="m6.3 14.7 6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34.1 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.5 1.6-1.5h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.4 0-4.1 1.5-4.1 4.2v2.3H7.5V14h2.7v8z"/></svg>'
IG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM21.9 7.9c-.1-1.6-.4-3-1.6-4.2S17.7 2.2 16.1 2.1C14.5 2 9.5 2 7.9 2.1c-1.6.1-3 .4-4.2 1.6S2.2 6.3 2.1 7.9C2 9.5 2 14.5 2.1 16.1c.1 1.6.4 3 1.6 4.2s2.6 1.5 4.2 1.6c1.6.1 6.6.1 8.2 0 1.6-.1 3-.4 4.2-1.6s1.5-2.6 1.6-4.2c.1-1.6.1-6.6 0-8.2zM19.8 18a3.3 3.3 0 0 1-1.8 1.8c-1.3.5-4.3.4-5.7.4s-4.4.1-5.7-.4A3.3 3.3 0 0 1 4.8 18c-.5-1.3-.4-4.3-.4-5.7s-.1-4.4.4-5.7A3.3 3.3 0 0 1 6.6 4.8C7.9 4.3 10.9 4.4 12.3 4.4s4.4-.1 5.7.4a3.3 3.3 0 0 1 1.8 1.8c.5 1.3.4 4.3.4 5.7s.1 4.4-.4 5.7z"/></svg>'

NAV = [("index.html", "Home"), ("about.html", "About Gill"), ("services.html", "Services"),
       ("health-testing.html", "Health Testing"), ("testimonials.html", "Testimonials"),
       ("faq.html", "FAQ"), ("contact.html", "Contact")]

BUSINESS_LD = {
  "@context": "https://schema.org", "@type": "HealthAndBeautyBusiness", "@id": SITE + "/#clinic",
  "name": NAME, "alternateName": ["The Natural Clinic NZ", "Natural Health Clinic HB"],
  "url": SITE + "/", "logo": SITE + "/images/logo.png", "image": SITE + "/images/og-image.jpg",
  "telephone": PHONE_TEL, "email": EMAIL,
  "address": {"@type": "PostalAddress", "streetAddress": "Ground Floor, Milton House, 1 Milton Road",
              "addressLocality": "Napier", "addressRegion": "Hawke's Bay", "postalCode": "4110", "addressCountry": "NZ"},
  "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
  "hasMap": MAPS_LINK,
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Wednesday"], "opens": "10:00", "closes": "17:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Thursday"], "opens": "11:00", "closes": "17:00"}],
  "founder": {"@type": "Person", "name": "Gillian Bradshaw-Murphy"},
  "areaServed": ["Napier", "Hastings", "Hawke's Bay", "New Zealand"],
  "sameAs": [FACEBOOK, INSTAGRAM],
  "potentialAction": {"@type": "ReserveAction", "target": BOOK, "name": "Book an appointment online"}
}

def header(active):
    cur = ' aria-current="page"'
    items = "".join(
        f'<li><a href="{href}"{cur if href == active else ""}>{label}</a></li>' for href, label in NAV)
    return f'''<a class="skip-link" href="#main">Skip to main content</a>
<div class="topbar">
  <div class="wrap">
    <div class="topbar__items">
      <a href="tel:{PHONE_TEL}">{ic("phone")} {PHONE_DISPLAY}</a>
      <a href="mailto:{EMAIL}">{ic("mail")} {EMAIL}</a>
    </div>
    <div class="topbar__items topbar__hours"><span>{ic("pin")} 1 Milton Road, Napier</span><span>{ic("clock")} Mon–Thu, by appointment</span></div>
  </div>
</div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="{NAME} — home">
      <img src="images/logo.png" alt="Natural Health Clinic Hawke's Bay logo" width="263" height="144">
    </a>
    <button class="nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu"><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      <ul class="nav__list">{items}</ul>
      <a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">{ic("calendar")} Book online<span class="visually-hidden"> (opens in a new tab)</span></a>
    </nav>
    <div class="nav-backdrop" aria-hidden="true"></div>
  </div>
</header>'''

def footer():
    links = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="footer-logo" href="index.html"><img src="images/logo.png" alt="Natural Health Clinic Hawke's Bay" width="263" height="144" loading="lazy"></a>
        <p>Personalised, integrative natural health care in Napier, Hawke's Bay, with in-clinic appointments and teleconsultations across New Zealand and overseas.</p>
        <div class="social">
          <a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook (opens in a new tab)">{FB_SVG}</a>
          <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram (opens in a new tab)">{IG_SVG}</a>
        </div>
      </div>
      <div>
        <h2>Explore</h2>
        <ul>{links}<li><a href="privacy.html">Privacy</a></li></ul>
      </div>
      <div>
        <h2>Opening hours</h2>
        <ul>
          <li>Monday · 10:00am – 5:00pm</li><li>Tuesday · 11:00am – 5:00pm</li>
          <li>Wednesday · 10:00am – 5:00pm</li><li>Thursday · 11:00am – 5:00pm</li>
          <li>Friday – Sunday · Closed</li><li>Closed public holidays</li>
        </ul>
      </div>
      <div>
        <h2>Get in touch</h2>
        <ul>
          <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>Ground Floor, Milton House<br>1 Milton Road, Napier 4110<br>New Zealand</li>
          <li><a href="{DIRECTIONS}" target="_blank" rel="noopener">Get directions →</a></li>
          <li><a href="{BOOK}" target="_blank" rel="noopener">Book online →</a></li>
        </ul>
      </div>
    </div>
    <p class="footer-disclaimer">The information on this website is general in nature and is not a substitute for advice from your GP or medical specialist. If you have an urgent medical concern, please contact your doctor or call 111 in an emergency.</p>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> {NAME}. All rights reserved.</span>
      <span><a href="privacy.html">Privacy &amp; confidentiality</a></span>
    </div>
  </div>
</footer>
<nav class="mobile-actions" aria-label="Quick actions">
  <a href="tel:{PHONE_TEL}">{ic("phone")}Call</a>
  <a href="contact.html">{ic("mail")}Message</a>
  <a class="primary" href="{BOOK}" target="_blank" rel="noopener">{ic("calendar")}Book</a>
</nav>
<script src="js/script.js" defer></script>'''

def page(fname, title, desc, body, active=None, extra_ld=None, crumbs=None):
    url = SITE + "/" + ("" if fname == "index.html" else fname)
    lds = [BUSINESS_LD] if fname in ("index.html", "contact.html") else []
    if crumbs:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": crumbs, "item": url}]})
    if extra_ld: lds.append(extra_ld)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    html = f'''<!DOCTYPE html>
<html lang="en-NZ" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#3d7a0a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/og-image.jpg">
<meta property="og:locale" content="en_NZ">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,400;6..12,600;6..12,700&family=Raleway:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
{ld}
</head>
<body>
{header(active or fname)}
<main id="main" tabindex="-1">
{body}
</main>
{footer()}
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(html)

def page_hero(title_html, lead, crumb, eyebrow):
    return f'''<section class="page-hero">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li aria-current="page">{crumb}</li></ol></nav>
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title_html}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>'''

def img(src, alt, w=900, h=600, eager=False, fallback=None, cls=""):
    fb = f' data-fallback="{fallback}"' if fallback else ' data-fallback=""'
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{src}" alt="{alt}" width="{w}" height="{h}" {load}{fb}{(" class=%s" % cls) if cls else ""}>'

def cta_band(h="Ready to take the next step?", p="Book online in a couple of clicks, or get in touch and we'll help you choose the right appointment."):
    return f'''<section class="section section--tight">
  <div class="wrap">
    <div class="cta-band reveal">
      <div><h2>{h}</h2><p>{p}</p></div>
      <div class="btn-row">
        <a class="btn btn--light" href="{BOOK}" target="_blank" rel="noopener">{ic("calendar")} Book online</a>
        <a class="btn btn--outline-light" href="tel:{PHONE_TEL}">{ic("phone")} Call the clinic</a>
      </div>
    </div>
  </div>
</section>'''

def hours_table():
    rows = [(1, "Monday", "10:00am – 5:00pm"), (2, "Tuesday", "11:00am – 5:00pm"), (3, "Wednesday", "10:00am – 5:00pm"),
            (4, "Thursday", "11:00am – 5:00pm"), (5, "Friday", "Closed"), (6, "Saturday", "Closed"), (0, "Sunday", "Closed")]
    trs = "".join(f'<tr data-day="{d}"><th scope="row">{n}</th><td>{t}</td></tr>' for d, n, t in rows)
    return f'<span class="open-status" data-open-status hidden></span><table class="hours"><caption class="visually-hidden">Opening hours</caption><tbody>{trs}</tbody></table><p style="font-size:.9rem;color:var(--ink-soft);margin:.8rem 0 0">Closed on public holidays.</p>'

def location_section(heading_level="h2"):
    return f'''<section class="section section--wash" id="location" aria-labelledby="loc-title">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">Find us</span>
      <{heading_level} id="loc-title">Visit the clinic in <strong>Napier</strong></{heading_level}>
      <p class="lead">We're on the ground floor of Milton House on Milton Road, Napier.</p>
    </div>
    <div class="location">
      <div>
        <div class="map-tabs" role="tablist" aria-label="Map view">
          <button role="tab" id="tab-map" aria-selected="true" type="button">Map</button>
          <button role="tab" id="tab-streetview" aria-selected="false" type="button" hidden>Street View</button>
        </div>
        <div class="map-card">
          <iframe id="map-frame" src="{MAP_EMBED}" title="Google Map showing Natural Health Clinic Hawke's Bay, 1 Milton Road, Napier" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
        </div>
      </div>
      <div class="loc-card">
        <ul class="info-list">
          <li><span class="icon">{ic("pin")}</span><div><strong>Address</strong><span>Ground Floor, Milton House<br>1 Milton Road, Napier 4110<br>Hawke's Bay, New Zealand</span></div></li>
          <li><span class="icon">{ic("phone")}</span><div><strong>Phone</strong><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></div></li>
          <li><span class="icon">{ic("mail")}</span><div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        </ul>
        {hours_table()}
        <div class="btn-row">
          <a class="btn btn--primary" href="{DIRECTIONS}" target="_blank" rel="noopener">{ic("compass")} Get directions</a>
          <a class="btn btn--ghost" href="{STREETVIEW}" target="_blank" rel="noopener">{ic("street")} Street View</a>
        </div>
        <a href="{MAPS_LINK}" target="_blank" rel="noopener" style="font-weight:600">Open our listing on Google Maps →</a>
      </div>
    </div>
  </div>
</section>'''

def google_panel():
    return f'''<div class="google-panel reveal">
  <div class="g">{GOOGLE_G}<div><h3>Reviews on Google</h3><p>Read what clients say about us on our Google Business Profile, or share your own experience.</p></div></div>
  <div class="btn-row">
    <a class="btn btn--ghost" href="{MAPS_CID}" target="_blank" rel="noopener">Read our Google reviews</a>
    <a class="btn btn--primary" href="{MAPS_LINK}" target="_blank" rel="noopener">{ic("star")} Leave a review</a>
  </div>
</div>'''

# Testimonials — summarised from the six testimonials on the previous website.
# (The sixth, attributed to "Raquel", was a vaccination promotion rather than a
# client account, so it is not shown.) Paste in the original wording before launch.
TESTIMONIALS = [
  ("Jill", "Came to the clinic after more than a year of digestive symptoms and food intolerances that hadn't settled with conventional care, and says she is now feeling much better, with most of her intolerances gone."),
  ("Nicola", "Says her mood has lifted noticeably and she no longer relies on sleeping tablets — so much so that she asked to cancel her next appointment."),
  ("Carol", "Describes Gill as thorough, approachable and caring, values the regular follow-up from Kelly, and recommends the clinic."),
  ("Paula", "She and her children have all seen Gill, whom she describes as thorough and knowledgeable, and she says the family's health has improved."),
  ("Kel", "Describes the service as professional, friendly and awesome."),
]
def quote(n, t):
    return f'<article class="quote-card reveal"><div class="mark" aria-hidden="true">“</div><p>{t}</p><footer>{n}<small>Clinic client</small></footer></article>'

# ------------------------------------------------------------------ HOME
services_cards = [
  ("Health &amp; wellbeing consultations", "A personalised look at your health, nutrition and lifestyle, with testing where it's helpful.", IMG["herbs"], "Glass jars of dried herbs and spices on a wooden table", "services.html#consultation"),
  ("Health testing", "Worldwide testing including Fit-genes genetics, hormones, and blood, urine, saliva and stool analysis.", IMG["mortar"], "Herbs being ground with a mortar and pestle", "health-testing.html"),
  ("Acupuncture", "Drawing on Gill's training in Chinese medicine, on its own or combined with other treatments.", IMG["acupuncture"], "Fine acupuncture needles placed in the skin", "services.html#acupuncture"),
  ("Cupping", "A traditional therapy using glass cups on the skin, often paired with acupuncture or massage.", IMG["cupping"], "Glass cupping therapy cups on a person's back", "services.html#cupping"),
  ("Reflexology", "Gentle, focused work on the feet — the therapy that first started Gill's natural health journey.", IMG["reflexology"], "A person receiving a relaxing foot treatment", "services.html#reflexology"),
  ("Nutrition &amp; remedial massage", "Nutritional consultations and remedial massage, booked separately or together.", IMG["massage"], "A therapist giving a back massage", "services.html#massage"),
]
cards_html = "".join(f'''<article class="card reveal">
  <div class="card__img">{img(s, a, 900, 563)}</div>
  <div class="card__body"><h3>{t}</h3><p>{d}</p><a class="card__link" href="{h}">Learn more<span class="visually-hidden"> about {t}</span></a></div>
</article>''' for t, d, s, a, h in services_cards)

home = f'''<section class="hero">
  <svg class="hero__leaf" viewBox="0 0 24 24" fill="#5aa80e" aria-hidden="true"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/></svg>
  <div class="wrap">
    <div>
      <span class="eyebrow">Napier · Hawke's Bay</span>
      <h1>Personalised natural health care, <strong>one patient at a time</strong></h1>
      <p class="lead">Integrative care that brings together Western, Chinese and holistic approaches — with consultations, worldwide health testing and treatments such as acupuncture, cupping and reflexology, all under one roof.</p>
      <div class="btn-row">
        <a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">{ic("calendar")} Book an appointment</a>
        <a class="btn btn--ghost" href="services.html">Explore our services</a>
      </div>
      <div class="hero__meta">
        <span>{ic("leaf")} Integrative, personalised care</span>
        <span>{ic("globe")} In-clinic &amp; teleconsultations</span>
        <span>{ic("users")} For all ages</span>
      </div>
    </div>
    <div class="hero__media">
      <div class="frame">{img(IMG["plants"], "Hands gently holding fresh green plants", 900, 1125, eager=True)}</div>
      <div class="hero__badge"><span class="num">40+</span><p>years of study, clinical practice and teaching in health</p></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="intro-title">
  <div class="wrap split">
    <div class="split__media reveal">
      <figure class="frame" style="margin:0">{img(GILL[0], "Gillian (Gill) Bradshaw-Murphy, founder of Natural Health Clinic Hawke's Bay", 800, 920, fallback=GILL[1])}</figure>
    </div>
    <div class="reveal">
      <span class="eyebrow">Welcome to the clinic</span>
      <h2 id="intro-title">A growing clinic with the same <strong>personal touch</strong></h2>
      <p>Natural Health Clinic Hawke's Bay is run by Gill and her team. We offer patient-centred care, worldwide testing and health education to our community — a one-stop shop for many concerns at any age.</p>
      <p>Whether you're recovering from an injury, looking for natural support alongside a diagnosis or ongoing condition, or simply want to feel your best as you age, we'll take the time to understand you and build a plan around your nutrition, lifestyle and treatment.</p>
      <ul class="ticks">
        <li>Over 40 years of study, clinical practice and teaching in the UK, Thailand, the USA and New Zealand</li>
        <li>Integrative, personalised approach combining Western, Chinese and holistic medicine</li>
        <li>Established referral network of practitioners across Hawke's Bay</li>
      </ul>
      <a class="btn btn--ghost" href="about.html">Meet Gill {ic("arrow")}</a>
    </div>
  </div>
</section>

<section class="section section--wash" aria-labelledby="services-title">
  <div class="wrap">
    <div class="section-head center reveal">
      <span class="eyebrow">What we offer</span>
      <h2 id="services-title">Services to support your <strong>health &amp; wellbeing</strong></h2>
      <p class="lead">Book a single service or combine them — for example, massage with a nutrition consultation, or reflexology with acupuncture.</p>
    </div>
    <div class="grid grid-3">{cards_html}</div>
    <p style="text-align:center;margin-top:2.5rem"><a class="btn btn--primary" href="services.html">See all services</a></p>
  </div>
</section>

<section class="section" aria-labelledby="who-title">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Who we help</span>
      <h2 id="who-title">Care for every stage of life</h2>
    </div>
    <div class="grid grid-4">
      <div class="icon-card reveal"><div class="icon">{ic("heart")}</div><h3>Ongoing conditions</h3><p>People looking for natural approaches alongside a diagnosis or a long-standing health concern.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("sprout")}</div><h3>Recovery from injury</h3><p>Support while you recover, with treatments that can be combined to suit you.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("leaf")}</div><h3>Optimal health &amp; healthy ageing</h3><p>Feeling fine, but wondering if your body could be working better? We can help you find out.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("globe")}</div><h3>Clients near &amp; far</h3><p>In-clinic appointments in Napier, plus teleconsultations across New Zealand and internationally.</p></div>
    </div>
  </div>
</section>

<section class="section section--wash" aria-labelledby="process-title">
  <div class="wrap">
    <div class="section-head center reveal">
      <span class="eyebrow">How it works</span>
      <h2 id="process-title">Getting started is simple</h2>
    </div>
    <ol class="steps">
      <li class="reveal"><h3>Get in touch</h3><p>Book online, call or send us a message. Not sure what you need? Just ask — we'll guide you.</p></li>
      <li class="reveal"><h3>Your consultation</h3><p>We take time to understand your health history, lifestyle, nutrition and goals.</p></li>
      <li class="reveal"><h3>Testing if helpful</h3><p>Where it's useful, we can arrange testing through our worldwide diagnostic service.</p></li>
      <li class="reveal"><h3>Your personal plan</h3><p>A plan built around you, with treatments, nutrition and follow-up support.</p></li>
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="why-title">
  <div class="wrap split split--reverse">
    <div class="split__media reveal">
      <figure class="frame landscape" style="margin:0">{img(IMG["tea"], "A clear cup of herbal tea on a wooden surface", 1000, 750)}</figure>
    </div>
    <div class="reveal">
      <span class="eyebrow">Why choose us</span>
      <h2 id="why-title">Exceeding expectations, <strong>one patient at a time</strong></h2>
      <ul class="ticks">
        <li><strong>Personal service</strong> — the same intimate, one-to-one care as the clinic grows.</li>
        <li><strong>Integrative approach</strong> — Western, Chinese and holistic medicine working together.</li>
        <li><strong>Worldwide testing</strong> — genetics, hormones, blood, urine, saliva and stool analysis.</li>
        <li><strong>Connected care</strong> — Gill works alongside osteopaths, chiropractors, doctors, acupuncturists and herbalists.</li>
        <li><strong>Health education</strong> — helping you understand your health so you can make well-informed choices.</li>
        <li><strong>Natural &amp; herbal products</strong> — access to a large catalogue of natural and herbal products.</li>
      </ul>
      <a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">{ic("calendar")} Book online</a>
    </div>
  </div>
</section>

<section class="section section--wash" aria-labelledby="t-title">
  <div class="wrap">
    <div class="section-head center reveal">
      <span class="eyebrow">Client stories</span>
      <h2 id="t-title">What our clients say</h2>
    </div>
    <div class="grid grid-3">{"".join(quote(n, t) for n, t in TESTIMONIALS[1:4])}</div>
    <p class="note" style="margin-top:1.5rem;max-width:760px;margin-inline:auto">Summarised from testimonials shared by clinic clients. Individual experiences vary.</p>
    {google_panel()}
  </div>
</section>

<section class="section" aria-labelledby="faq-title">
  <div class="wrap">
    <div class="section-head center reveal">
      <span class="eyebrow">Questions</span>
      <h2 id="faq-title">Frequently asked questions</h2>
    </div>
    <div class="faq">
      <details><summary>How do I book an appointment?</summary><div class="answer"><p>You can <a href="{BOOK}" target="_blank" rel="noopener">book online</a> at any time, call us on <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>, email <a href="mailto:{EMAIL}">{EMAIL}</a>, or send a message through our <a href="contact.html">contact form</a>.</p></div></details>
      <details><summary>I'm not sure which service I need — can you help?</summary><div class="answer"><p>Absolutely. Get in touch and tell us a little about what's going on, and we'll suggest the right starting point.</p></div></details>
      <details><summary>Can I combine treatments?</summary><div class="answer"><p>Yes. Services can be booked on their own or together — for example, massage with a nutrition consultation, or reflexology with acupuncture.</p></div></details>
      <details><summary>Do you offer online consultations?</summary><div class="answer"><p>Yes. As well as in-clinic appointments in Napier, Gill offers teleconsultations to clients throughout New Zealand and internationally.</p></div></details>
    </div>
    <p style="text-align:center;margin-top:2rem"><a href="faq.html" class="btn btn--ghost">View all FAQs</a></p>
  </div>
</section>

{location_section()}
{cta_band()}'''
page("index.html", "Natural Health Clinic Hawke's Bay | Natural Health & Acupuncture, Napier",
     "Personalised natural health care in Napier, Hawke's Bay: wellbeing consultations, worldwide health testing, acupuncture, cupping, reflexology, massage and nutrition. Book online.",
     home)

# ------------------------------------------------------------------ ABOUT
person_ld = {"@context": "https://schema.org", "@type": "Person", "name": "Gillian Bradshaw-Murphy", "alternateName": "Gill Bradshaw-Murphy",
             "jobTitle": "Founder & Owner", "worksFor": {"@id": SITE + "/#clinic"}, "url": SITE + "/about.html"}
about = f'''{page_hero('Meet <strong>Gill</strong> &amp; the clinic', "Natural Health Clinic Hawke's Bay was founded by Gillian Bradshaw-Murphy, whose lifelong interest in how the body heals shapes everything we do.", "About Gill", "About us")}

<section class="section" aria-labelledby="gill-title">
  <div class="wrap profile">
    <figure class="profile__photo" style="margin:0">
      {img(GILL[0], "Portrait of Gillian Bradshaw-Murphy", 800, 1000, fallback=GILL[1])}
      <figcaption><strong>Gillian Bradshaw-Murphy</strong>Founder &amp; Owner</figcaption>
    </figure>
    <div>
      <span class="eyebrow">Founder &amp; owner</span>
      <h2 id="gill-title">Gillian Bradshaw-Murphy</h2>
      <p class="lead">Gill has studied Human Biology since childhood and has more than 40 years of study, clinical practice, teaching and lecturing behind her — in the UK, Thailand, the USA and New Zealand.</p>
      <p>She practises integrative, personalised medicine, combining Western, Chinese and holistic approaches. Her training includes a wide range of testing methods — blood, stool, saliva, hair, hormone and genetic analysis — so that care can be guided by a clear picture of what's happening in your body.</p>
      <p>Gill works alongside osteopaths, chiropractors, doctors, acupuncturists and herbalists, and has an established referral network in Hawke's Bay. She sees clients in the clinic and by teleconsultation, both in New Zealand and internationally, and has access to a large catalogue of natural and herbal products.</p>
      <ul class="chips" aria-label="Areas of training">
        <li>Integrative medicine</li><li>Chinese medicine</li><li>Nutrition</li><li>Reflexology</li><li>Health testing</li><li>Health education</li>
      </ul>

      <h2 style="margin-top:3rem">Gill's journey</h2>
      <ol class="timeline">
        <li><h3>A childhood fascination</h3><p>At nine, Gill helped care for her grandmother after major heart surgery — she was one of the first women to receive a pig heart valve at Hammersmith Hospital in the 1960s. Watching the scar heal sparked a lifelong curiosity about how the body repairs itself.</p></li>
        <li><h3>Human Biology at school</h3><p>From 11 to 17, Gill studied Human Biology with an inspiring, hands-on teacher, deepening her interest in how the body works.</p></li>
        <li><h3>Motherhood &amp; natural health</h3><p>When her daughter was diagnosed with bronchial asthma, Gill learned reflexology to help her through night-time attacks. That led her to explore natural approaches and gain several qualifications in alternative medicine and natural supplements.</p></li>
        <li><h3>Clinics in the UK &amp; training abroad</h3><p>Gill lived, trained and ran clinics in the UK, and travelled to the USA, Europe and Thailand for further training.</p></li>
        <li><h3>2006 — A new home in New Zealand</h3><p>Gill moved to New Zealand and established her practice in Napier.</p></li>
        <li><h3>2010 — Chinese medicine study</h3><p>She began a four-year Bachelor of Health Science and Chinese Medicine in Wellington, travelling there weekly and running her Napier clinic at weekends.</p></li>
        <li><h3>A personal health journey</h3><p>In her final year of study, Gill was diagnosed with breast cancer. Through surgery, reconstruction and recovery — and supporting her husband through unexpected heart surgery — her training in both Western and Chinese medicine helped her make informed decisions about her own care.</p></li>
        <li><h3>Today</h3><p>Those experiences deepened Gill's commitment to helping others understand their health and make well-informed choices. As she likes to ask: you think your body is working OK — but could it be working better?</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="section section--wash" aria-labelledby="clinic-title">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">The clinic</span>
      <h2 id="clinic-title">Patient-centred care in the heart of <strong>Napier</strong></h2>
      <p class="lead">We provide high-quality, patient-centred care, worldwide testing and health education to our community. Our practitioners and administrative team work together so that, even as we grow, every client still receives the same intimate, personal service.</p>
    </div>
    <div class="gallery">
      <figure class="reveal">{img(CLINIC_A[0], "Natural Health Clinic Hawke's Bay, Napier", 1000, 750, fallback=CLINIC_A[1])}</figure>
      <figure class="reveal">{img(CLINIC_B[0], "Natural Health Clinic Hawke's Bay, Napier", 1000, 750, fallback=CLINIC_B[1])}</figure>
      <figure class="reveal">{img(IMG["herbs"], "Jars of dried herbs and natural products", 1000, 750)}</figure>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="values-title">
  <div class="wrap">
    <div class="section-head center reveal"><span class="eyebrow">Our approach</span><h2 id="values-title">What you can expect</h2></div>
    <div class="grid grid-3">
      <div class="icon-card reveal"><div class="icon">{ic("heart")}</div><h3>Time to listen</h3><p>Personal, unhurried appointments focused on you and your whole health picture.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("book")}</div><h3>Health education</h3><p>Clear explanations so you understand your health and can make well-informed choices.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("shield")}</div><h3>Confidential &amp; respectful</h3><p>Your health information is treated with care and kept confidential. <a href="privacy.html">Read our privacy statement</a>.</p></div>
    </div>
  </div>
</section>
{cta_band("Would you like to talk with Gill?", "Book a consultation in the clinic or online, or get in touch with any questions first.")}'''
page("about.html", "About Gill Bradshaw-Murphy | Natural Health Clinic Hawke's Bay",
     "Meet Gillian Bradshaw-Murphy, founder of Natural Health Clinic Hawke's Bay in Napier, with 40+ years of study and practice in integrative Western, Chinese and holistic health.",
     about, extra_ld=person_ld, crumbs="About Gill")

# ------------------------------------------------------------------ SERVICES
def service_block(sid, eyebrow, title, paras, ticks, image, alt, reverse=False):
    t = f'<ul class="ticks">{"".join(f"<li>{x}</li>" for x in ticks)}</ul>' if ticks else ""
    p = "".join(f"<p>{x}</p>" for x in paras)
    return f'''<article class="service split{" split--reverse" if reverse else ""}" id="{sid}">
  <div class="split__media reveal"><figure class="frame landscape" style="margin:0">{img(image, alt, 1000, 750)}</figure></div>
  <div class="reveal">
    <span class="eyebrow">{eyebrow}</span>
    <h2>{title}</h2>{p}{t}
    <a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">{ic("calendar")} Book now</a>
  </div>
</article>'''

services = f'''{page_hero('Our <strong>services</strong>', "A personalised service covering health and wellbeing — nutrition, lifestyle and treatments to support recovery, optimal health and healthy ageing.", "Services", "What we offer")}
<section class="section" style="padding-top:2rem">
  <div class="wrap">
    <nav aria-label="Services on this page"><ul class="service-index">
      <li><a href="#consultation">Consultations &amp; testing</a></li><li><a href="#acupuncture">Acupuncture</a></li>
      <li><a href="#cupping">Cupping</a></li><li><a href="#reflexology">Reflexology</a></li>
      <li><a href="#massage">Remedial massage</a></li><li><a href="#nutrition">Nutrition</a></li><li><a href="#more">More therapies</a></li>
    </ul></nav>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    {service_block("consultation", "Start here", "Health &amp; wellbeing consultations",
      ["Your consultation is a chance to look at the whole picture — your health history, symptoms, nutrition, lifestyle and goals. Gill brings together Western, Chinese and holistic approaches to build a plan that's personal to you.",
       "Where it would help, testing can be arranged through our worldwide diagnostic service."],
      ["In-clinic in Napier, or by teleconsultation in NZ and internationally", "Personalised plan covering nutrition, lifestyle and treatment", "Access to a large catalogue of natural and herbal products"],
      IMG["herbs"], "Glass jars and copper containers of dried herbs")}
    <p style="margin:-1rem 0 0"><a href="health-testing.html" style="font-weight:700">Learn about health testing →</a></p>
    {service_block("acupuncture", "Chinese medicine", "Acupuncture",
      ["Acupuncture involves placing very fine needles at specific points on the body. It's an important part of traditional Chinese medicine, which Gill studied through a four-year Bachelor of Health Science programme in Wellington.",
       "Acupuncture can be booked on its own or combined with other treatments, such as reflexology or cupping."], [],
      IMG["acupuncture"], "Fine acupuncture needles placed in the skin", reverse=True)}
    {service_block("cupping", "Traditional therapy", "Cupping",
      ["Cupping is a traditional therapy in which cups are placed on the skin to create gentle suction. It's often used alongside acupuncture or massage as part of a wider treatment plan."], [],
      IMG["cupping"], "Glass cupping cups on a person's back")}
    {service_block("reflexology", "Where it all began", "Reflexology",
      ["Reflexology uses gentle, focused pressure on the feet. It holds a special place at the clinic: Gill first learned reflexology to help her daughter during night-time asthma attacks, which sparked her career in natural health.",
       "Reflexology pairs well with acupuncture, or can be enjoyed on its own."], [],
      IMG["reflexology"], "A person receiving a foot treatment in a calm room", reverse=True)}
    {service_block("massage", "Hands-on care", "Remedial massage",
      ["Remedial massage focuses on muscles and soft tissue, and can be booked on its own or combined with a nutrition consultation or other treatments."], [],
      IMG["massage"], "A therapist giving a back massage")}
    {service_block("nutrition", "Food &amp; lifestyle", "Nutritional consultations",
      ["Nutrition sits at the heart of a personalised health plan. A nutritional consultation looks at what you eat, how you live and what your body needs, and can be guided by testing where appropriate."], [],
      IMG["veg"], "A table of colourful fresh vegetables", reverse=True)}
  </div>
</section>
<section class="section section--wash" id="more" aria-labelledby="more-title">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">More therapies</span><h2 id="more-title">Additional treatments</h2>
    <p class="lead">These can be booked separately or added to another appointment. Please ask if you'd like more information.</p></div>
    <div class="mini-grid">
      <div class="mini reveal" id="aromatherapy"><h3>Aromatherapy</h3><p>Treatments using plant-based essential oils, often combined with massage.</p></div>
      <div class="mini reveal" id="ear-candling"><h3>Ear candling</h3><p>A gentle, relaxing treatment in which a hollow candle is placed at the outer ear.</p></div>
      <div class="mini reveal" id="facial-drainage"><h3>Facial drainage</h3><p>A light, rhythmic facial massage technique.</p></div>
      <div class="mini reveal" id="fit-genes"><h3>Fit-genes genetic testing</h3><p>Genetic testing to help personalise nutrition and lifestyle advice. <a href="health-testing.html">More on testing</a>.</p></div>
    </div>
    <div class="panel panel--wash" style="margin-top:2.5rem;background:#fff">
      <h3 style="margin-bottom:.4rem">Not sure which service is right for you?</h3>
      <p style="margin-bottom:1.2rem;color:var(--ink-soft)">Services can be booked separately or combined. Get in touch and we'll help you choose the best place to start.</p>
      <div class="btn-row"><a class="btn btn--primary" href="contact.html">Ask a question</a><a class="btn btn--ghost" href="{BOOK}" target="_blank" rel="noopener">Book online</a></div>
    </div>
  </div>
</section>
{cta_band()}'''
page("services.html", "Services | Acupuncture, Cupping, Reflexology & Nutrition in Napier",
     "Health and wellbeing consultations, acupuncture, cupping, reflexology, remedial massage, nutrition, aromatherapy and more at Natural Health Clinic Hawke's Bay, Napier.",
     services, crumbs="Services")

# ------------------------------------------------------------------ TESTING
testing = f'''{page_hero('Worldwide <strong>health testing</strong>', "Understanding what's happening in your body helps us build a plan that's truly personal. We offer a worldwide diagnostic service with a wide range of tests.", "Health Testing", "Diagnostic service")}
<section class="section" aria-labelledby="tests-title">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Tests available</span><h2 id="tests-title">What we can test</h2>
    <p class="lead">Gill is trained in a wide range of testing methods. Your consultation helps decide which tests, if any, would be useful for you.</p></div>
    <div class="grid grid-3">
      <div class="icon-card reveal"><div class="icon">{ic("sprout")}</div><h3>Genetic testing (Fit-genes)</h3><p>Genetic insights to help personalise nutrition and lifestyle advice.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("heart")}</div><h3>Hormone testing</h3><p>A look at hormone levels as part of your wider health picture.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("flask")}</div><h3>Blood testing</h3><p>Blood analysis to guide your personalised plan.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("flask")}</div><h3>Urine &amp; saliva testing</h3><p>Non-invasive samples that can be collected easily.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("leaf")}</div><h3>Stool testing</h3><p>Analysis that can offer insight into digestive health.</p></div>
      <div class="icon-card reveal"><div class="icon">{ic("globe")}</div><h3>Worldwide service</h3><p>Testing is available for clients in New Zealand and overseas.</p></div>
    </div>
  </div>
</section>
<section class="section section--wash" aria-labelledby="t-how">
  <div class="wrap">
    <div class="section-head center reveal"><span class="eyebrow">The process</span><h2 id="t-how">How testing works</h2></div>
    <ol class="steps">
      <li class="reveal"><h3>Consultation</h3><p>We talk through your health, history and goals, in the clinic or online.</p></li>
      <li class="reveal"><h3>Choosing tests</h3><p>Together we decide which tests, if any, would be most helpful.</p></li>
      <li class="reveal"><h3>Your results</h3><p>Gill explains your results clearly, so you understand what they mean for you.</p></li>
      <li class="reveal"><h3>Your plan</h3><p>Results help shape your personalised nutrition, lifestyle and treatment plan.</p></li>
    </ol>
    <p class="note" style="margin-top:2rem">Please contact the clinic for current test options, sample requirements and fees. Testing at the clinic complements — and doesn't replace — care from your GP.</p>
  </div>
</section>
{cta_band("Curious about testing?", "Get in touch to talk about which tests might suit you, or book a consultation to get started.")}'''
page("health-testing.html", "Health Testing in Napier | Genetic, Hormone, Blood & Stool Tests",
     "Worldwide health testing through Natural Health Clinic Hawke's Bay: Fit-genes genetic testing, hormone, blood, urine, saliva and stool analysis, guided by a personal consultation.",
     testing, crumbs="Health Testing")

# ------------------------------------------------------------------ TESTIMONIALS
testi = f'''{page_hero('Client <strong>testimonials</strong>', "We're grateful to every client who has shared their experience with us.", "Testimonials", "Kind words")}
<section class="section" aria-labelledby="tt">
  <div class="wrap">
    <h2 id="tt" class="visually-hidden">Testimonials from clients</h2>
    <div class="grid grid-3">{"".join(quote(n, t) for n, t in TESTIMONIALS)}</div>
    <p class="note" style="margin-top:2rem">These are summaries of testimonials shared by clinic clients. Individual experiences vary, and results can't be guaranteed.</p>
    {google_panel()}
  </div>
</section>
{cta_band("Start your own health journey", "Book online, or get in touch to talk about how we can help.")}'''
page("testimonials.html", "Client Testimonials | Natural Health Clinic Hawke's Bay",
     "Read what clients say about Natural Health Clinic Hawke's Bay in Napier, and find our reviews on Google.",
     testi, crumbs="Testimonials")

# ------------------------------------------------------------------ FAQ
FAQ = [
 ("Booking &amp; appointments", [
  ("How do I book an appointment?", f'You can <a href="{BOOK}" target="_blank" rel="noopener">book online</a> at any time, call us on <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>, email <a href="mailto:{EMAIL}">{EMAIL}</a>, or use our <a href="contact.html">contact form</a>.'),
  ("What are your opening hours?", "Monday 10:00am–5:00pm, Tuesday 11:00am–5:00pm, Wednesday 10:00am–5:00pm and Thursday 11:00am–5:00pm. We're closed Friday to Sunday and on public holidays."),
  ("How much does an appointment cost?", f'Please check our <a href="{BOOK}" target="_blank" rel="noopener">online booking page</a> or contact the clinic for current fees.'),
  ("Do you offer online consultations?", "Yes. As well as in-clinic appointments in Napier, Gill offers teleconsultations to clients throughout New Zealand and internationally."),
 ]),
 ("Services &amp; treatment", [
  ("I'm not sure which service I need — can you help?", f'Of course. <a href="contact.html">Get in touch</a> and tell us a little about what\'s going on, and we\'ll suggest the right place to start.'),
  ("Can I combine treatments?", "Yes. Services can be booked separately or combined — for example, massage with a nutrition consultation, or reflexology with acupuncture."),
  ("What services do you offer?", f'Health and wellbeing consultations and testing, acupuncture, reflexology, cupping, remedial massage, aromatherapy, ear candling, facial drainage, Fit-genes genetic testing and nutritional consultations. See <a href="services.html">our services</a> for more.'),
  ("Who can you help?", "We see clients of all ages — whether you're recovering from an injury, looking for natural approaches alongside a diagnosis or ongoing condition, or wanting to support optimal health and healthy ageing."),
  ("What kinds of health tests are available?", f'We offer a worldwide diagnostic service including Fit-genes genetic testing, hormone testing, and blood, urine, saliva and stool analysis. <a href="health-testing.html">Learn more about testing</a>.'),
  ("Can I see you alongside my GP?", "Yes. Gill works alongside a range of practitioners, including doctors, osteopaths, chiropractors, acupuncturists and herbalists, and has an established referral network in Hawke's Bay. Natural therapies are offered alongside, not instead of, care from your GP."),
 ]),
 ("Visiting the clinic", [
  ("Where is the clinic?", f'We\'re on the Ground Floor of Milton House, 1 Milton Road, Napier 4110. <a href="{DIRECTIONS}" target="_blank" rel="noopener">Get directions</a>.'),
  ("Who will I see?", f'Our founder, Gillian (Gill) Bradshaw-Murphy, works with a small team of practitioners and administrative staff. <a href="about.html">Read more about Gill</a>.'),
  ("Is my information kept confidential?", f'Yes. Your personal and health information is treated with care and handled in line with New Zealand privacy law. See our <a href="privacy.html">privacy statement</a>.'),
 ]),
]
import re
def strip(h): return re.sub(r"<[^>]+>", "", h).replace("&amp;", "&")
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
  {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for _, qs in FAQ for q, a in qs]}
faq_html = "".join(f'''<div class="faq-group"><h2>{g}</h2><div class="faq">{"".join(f"<details><summary>{q}</summary><div class=answer><p>{a}</p></div></details>" for q, a in qs)}</div></div>''' for g, qs in FAQ)
faq = f'''{page_hero('Frequently asked <strong>questions</strong>', "Answers to common questions about booking, our services and visiting the clinic. If you can't find what you're looking for, we're happy to help.", "FAQ", "Help")}
<section class="section">
  <div class="wrap">{faq_html}
    <div class="panel panel--wash" style="max-width:860px;margin:3rem auto 0;text-align:center">
      <h2 style="font-size:1.5rem">Still have a question?</h2>
      <p style="color:var(--ink-soft)">Call, email or send us a message and we'll get back to you.</p>
      <div class="btn-row" style="justify-content:center"><a class="btn btn--primary" href="contact.html">Contact us</a><a class="btn btn--ghost" href="tel:{PHONE_TEL}">{ic("phone")} {PHONE_DISPLAY}</a></div>
    </div>
  </div>
</section>'''
page("faq.html", "FAQ | Natural Health Clinic Hawke's Bay, Napier",
     "Answers to common questions about booking, opening hours, services, testing, teleconsultations and visiting Natural Health Clinic Hawke's Bay in Napier.",
     faq, extra_ld=faq_ld, crumbs="FAQ")

# ------------------------------------------------------------------ CONTACT
contact = f'''{page_hero('Get in <strong>touch</strong>', "Have a question, or not sure where to start? Send us a message, call or book online — we're here to help.", "Contact", "Contact us")}
<section class="section" aria-labelledby="form-title">
  <div class="wrap split" style="align-items:start">
    <div class="panel reveal">
      <h2 id="form-title" style="font-size:1.7rem">Send us a message</h2>
      <p style="color:var(--ink-soft)">Fields marked <span style="color:#b3261e">*</span> are required. Please don't include urgent medical information — if you need urgent help, contact your GP or call 111.</p>
      <form id="contact-form" class="form" novalidate>
        <div class="row">
          <div class="field"><label for="f-name">Name <span class="req">*</span></label><input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="e-name"><p class="error" id="e-name" role="alert"></p></div>
          <div class="field"><label for="f-email">Email <span class="req">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required aria-describedby="e-email"><p class="error" id="e-email" role="alert"></p></div>
        </div>
        <div class="row">
          <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" aria-describedby="e-phone"><p class="error" id="e-phone" role="alert"></p></div>
          <div class="field"><label for="f-topic">What's it about?</label>
            <select id="f-topic" name="topic">
              <option>General enquiry</option><option>Health &amp; wellbeing consultation</option><option>Health testing</option>
              <option>Acupuncture</option><option>Cupping</option><option>Reflexology</option><option>Remedial massage</option>
              <option>Nutrition</option><option>Teleconsultation</option><option>Other</option>
            </select></div>
        </div>
        <fieldset class="field" style="border:0;padding:0;margin:0"><legend style="font-family:var(--font-head);font-weight:600;font-size:.95rem;margin-bottom:.4rem">Preferred contact method</legend>
          <label class="checkbox" style="display:inline-flex;margin-right:1.2rem"><input type="radio" name="contact_pref" value="Email" checked> Email</label>
          <label class="checkbox" style="display:inline-flex"><input type="radio" name="contact_pref" value="Phone"> Phone</label>
        </fieldset>
        <div class="field"><label for="f-message">Message <span class="req">*</span></label><textarea id="f-message" name="message" required aria-describedby="e-message"></textarea><p class="error" id="e-message" role="alert"></p></div>
        <div class="hp" aria-hidden="true"><label for="f-website">Leave this empty</label><input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
        <div class="checkbox"><input id="f-consent" name="consent" type="checkbox" required aria-describedby="e-consent"><label for="f-consent">I'm happy for the clinic to contact me about my enquiry. See our <a href="privacy.html">privacy statement</a>.</label></div>
        <p class="error" id="e-consent" role="alert" style="color:#b3261e;font-size:.88rem;margin:-.6rem 0 0"></p>
        <button class="btn btn--primary" type="submit">Send message</button>
        <div id="form-status" class="form-status" role="status" aria-live="polite" tabindex="-1"></div>
      </form>
    </div>
    <div class="reveal">
      <div class="panel panel--wash">
        <h2 style="font-size:1.5rem">Contact details</h2>
        <ul class="info-list">
          <li><span class="icon">{ic("phone")}</span><div><strong>Phone</strong><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></div></li>
          <li><span class="icon">{ic("mail")}</span><div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
          <li><span class="icon">{ic("pin")}</span><div><strong>Address</strong><span>Ground Floor, Milton House<br>1 Milton Road, Napier 4110, New Zealand</span></div></li>
          <li><span class="icon">{ic("calendar")}</span><div><strong>Book online</strong><a href="{BOOK}" target="_blank" rel="noopener">Choose a time that suits you →</a></div></li>
        </ul>
      </div>
      <div class="panel" style="margin-top:1.5rem">
        <h2 style="font-size:1.5rem">Opening hours</h2>
        {hours_table()}
      </div>
    </div>
  </div>
</section>
{location_section()}
<section class="section section--tight"><div class="wrap">{google_panel()}</div></section>'''
page("contact.html", "Contact Us | Natural Health Clinic Hawke's Bay, 1 Milton Road, Napier",
     "Contact Natural Health Clinic Hawke's Bay: phone +64 210 423 258, email or visit us at Milton House, 1 Milton Road, Napier. Opening hours, map and online booking.",
     contact, crumbs="Contact")

# ------------------------------------------------------------------ PRIVACY
privacy = f'''{page_hero('Privacy &amp; <strong>confidentiality</strong>', "How we look after the personal and health information you share with us.", "Privacy", "Your information")}
<section class="section"><div class="wrap prose">
  <p>We respect your privacy. We collect and handle personal information in line with the New Zealand Privacy Act 2020 and the Health Information Privacy Code 2020.</p>
  <h2>What we collect</h2>
  <p>When you contact us or book an appointment, we may collect your name, contact details and information about your health that you choose to share with us.</p>
  <h2>How we use it</h2>
  <ul><li>To respond to your enquiry and manage your appointments.</li><li>To provide your care and keep accurate clinical records.</li><li>To communicate with other health practitioners only with your consent, or where the law allows.</li></ul>
  <h2>Online booking and this website</h2>
  <p>Online bookings are handled by our booking provider, Timely (GetTimely), under its own privacy policy. This website uses Google Maps and Google Fonts, which may collect technical information such as your IP address. The contact form does not store your information on this website.</p>
  <h2>Accessing and correcting your information</h2>
  <p>You may ask to see or correct the information we hold about you at any time. Please contact us on <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <p class="note">This statement is a starting template and should be reviewed by the clinic before publishing.</p>
</div></section>'''
page("privacy.html", "Privacy & Confidentiality | Natural Health Clinic Hawke's Bay",
     "How Natural Health Clinic Hawke's Bay collects, uses and protects your personal and health information.",
     privacy, active="privacy.html", crumbs="Privacy")

# ------------------------------------------------------------------ 404, robots, sitemap
notfound = f'''<section class="page-hero" style="text-align:center;padding:6rem 0"><div class="wrap">
<span class="eyebrow">Page not found</span><h1>Sorry, we couldn't find that page</h1>
<p class="lead" style="margin-inline:auto">It may have moved. Try one of these instead:</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn--primary" href="index.html">Home</a><a class="btn btn--ghost" href="services.html">Services</a><a class="btn btn--ghost" href="contact.html">Contact</a></div>
</div></section>'''
page("404.html", "Page not found | Natural Health Clinic Hawke's Bay", "The page you were looking for couldn't be found.", notfound, active="")
with open(os.path.join(OUT, "404.html"), "r+", encoding="utf-8") as f:
    s = f.read().replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="theme-color"'); f.seek(0); f.write(s); f.truncate()

pages = ["", "about.html", "services.html", "health-testing.html", "testimonials.html", "faq.html", "contact.html", "privacy.html"]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"  <url><loc>{SITE}/{p}</loc></url>\n" for p in pages) + "</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("built", OUT)
