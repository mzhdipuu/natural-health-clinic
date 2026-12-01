# Natural Health Clinic Hawke's Bay: website redesign

This is a static, multi-page website built with HTML5, CSS3 and vanilla JavaScript. It has no frameworks and no build step.

## Running it locally
- Simplest way: open `index.html` in a browser.
- For a better test, serve the folder with `python3 -m http.server 8000` and open http://localhost:8000.
- To deploy, upload the whole folder to any static host, such as Netlify, Cloudflare Pages, cPanel, or Wix-to-static hosting.

## Pages
| File | Purpose |
|---|---|
| index.html | Home: hero, intro, services, who we help, process, why us, testimonials, FAQ, map, CTA |
| about.html | Gill's profile, Gill's journey timeline, the clinic, our approach |
| services.html | Consultations, acupuncture, cupping, reflexology, remedial massage, nutrition, plus aromatherapy, ear candling, facial drainage and Fit-genes |
| health-testing.html | Worldwide diagnostic testing |
| testimonials.html | Client testimonials and Google reviews links |
| faq.html | 13 FAQs with FAQPage structured data |
| contact.html | Validated form, details, hours, map, directions, Street View |
| privacy.html | Privacy statement **template that the clinic must review** |
| 404.html, sitemap.xml, robots.txt | Supporting files |

The old site's separate "The Clinic", "Welcome", "Meet the Team" and "Gill's Journey" pages are merged into Home and About.

The brief's gambling-support pages were **not** created because the clinic doesn't offer that service. The second Maps link in the brief points to a different organisation (Te Rangihaeata Oranga Trust, Hastings), so that link was not used.

## Brand
- Logo: `images/logo.png`, taken from the original. Only a 263×144 px version was available, so please supply a high-resolution or SVG logo for sharp display on retina screens.
- Colours sampled from the logo: grey `#767676`, leaf green `#5AA80E`, and leaf highlight `#C0E890`. Text and buttons use a darker green, `#3D7A0A`, to meet WCAG AA contrast.
- Fonts: Raleway (close to the logo's light sans-serif) for headings and Nunito Sans for body text, both from Google Fonts.

## Images
- Clinic photos and Gill's portrait are loaded directly from the existing Wix media library (static.wixstatic.com). They could not be downloaded in the build environment.
  - **Before launch, download them into `images/` and update the `src` paths.** If the Wix site is closed, these images will disappear. If an image fails to load, the script falls back to the original file and then to a soft placeholder.
  - The alt text for the two clinic photos is generic because their contents couldn't be checked. Please describe them properly.
- Additional photos come from Unsplash under the free Unsplash licence and are loaded from images.unsplash.com. For best performance, download and self-host them.

## Contact form
No backend is configured, so the form does not pretend to send.
- **Without a backend:** after validation, it opens the visitor's email app with the message pre-filled.
- **To send directly:** create a Formspree, Basin or Netlify Forms endpoint and paste it into `CONFIG.formEndpoint` at the top of `js/script.js`.
- A honeypot spam field is included.

## Google Maps, reviews, Street View
- **Map:** an official Google Maps embed (`output=embed`) of the clinic at 1 Milton Road, Napier. No API key is needed.
- **Get directions:** a Google Maps directions URL to the clinic coordinates. "Open our listing" uses the supplied short link.
- **Street View:** a button opens Google's own street-level view at the clinic's coordinates. Availability of imagery at that exact spot hasn't been verified.
  - To embed Street View on the page, add a Maps Embed API key to `CONFIG.mapsEmbedKey`. Restrict the key to your domain in Google Cloud Console. Embed API usage is free.
  - No 360° interior panorama was found for the listing, so none is shown.
- **Reviews:** the site doesn't display any reviews or star ratings, because live reviews couldn't be retrieved. Instead, it has "Read our Google reviews" and "Leave a review" buttons.
  - For a live review feed, use the Google Places API (Place Details → reviews) through a small server-side proxy so the key stays private. You must also follow Google's attribution rules. Alternatively, use a widget service such as Trustindex or Elfsight.
  - For a direct "write a review" link, use `https://search.google.com/local/writereview?placeid=YOUR_PLACE_ID`. The Place ID is in the Google Business Profile, or you can find it with Google's Place ID Finder.

## Testimonials: action needed
The six testimonials on the old site could only be read in summary, so they are **shown as clearly labelled summaries, not quotes**. They are in `TESTIMONIALS` in `build/build.py`, or you can edit the HTML directly.
- Please paste in the original wording with each client's permission.
- The "Raquel" entry was a vaccination promotion rather than a client review, so it was left out.
- New Zealand's ASA Therapeutic and Health Advertising Code limits testimonials that make health claims. Please review the wording against it.

## Information to confirm
- **Social links:** the old site linked to two Instagram accounts. This site uses `natural_health_clinic_hb` and Facebook `thenaturalclinicgill`.
- **Fees, team members (for example Kelly), and qualifications:** none were listed on the old site, so none were added.
- **Phone format:** kept as shown on the old site (+64 210 423 258).
- **Privacy statement:** review it and the footer disclaimer.
- **Domain:** canonical and Open Graph URLs assume https://www.thenaturalclinicnz.co.nz.

## SEO
Every page has a unique title and meta description, one H1, a logical H2/H3 hierarchy, a canonical URL, Open Graph and Twitter tags, and lazy-loaded images with alt text.

Structured data (JSON-LD):
- HealthAndBeautyBusiness with address, geo coordinates, hours and booking action
- Person (Gill)
- FAQPage
- BreadcrumbList

## Editing
The pages are generated from `build/build.py` so the header and footer stay identical. You can either:
- edit the HTML files directly, or
- edit the script and run `python3 build/build.py .`, which overwrites the HTML pages.
