#!/usr/bin/env python3
"""Build the Happy Events Photo Booth Lisboa site (PT at /, EN at /en/) into dist/.

All links are relative, so the same build works on GitHub Pages (/happy-events-lisbon/),
on a custom domain, or opened from a folder.
"""
import json, os, shutil, datetime
from pathlib import Path
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
DIST = ROOT / os.environ.get("OUT", "dist")
# PREVIEW=1 makes every link end in index.html (for hosts without folder index pages)
PREVIEW = os.environ.get("PREVIEW") == "1"
site = yaml.safe_load((ROOT / "data/site.yaml").read_text(encoding="utf-8"))
UI = yaml.safe_load((ROOT / "data/ui.yaml").read_text(encoding="utf-8"))

# page key -> path per language
PATHS = {
    "home": {"pt": "", "en": "en/"},
    "booths": {"pt": "cabines/", "en": "en/booths/"},
    "weddings": {"pt": "casamentos/", "en": "en/weddings/"},
    "corporate": {"pt": "eventos-corporativos/", "en": "en/corporate-events/"},
    "areas": {"pt": "zonas/", "en": "en/areas/"},
    "faq": {"pt": "perguntas-frequentes/", "en": "en/faq/"},
    "contact": {"pt": "contacto/", "en": "en/contact/"},
}
AREA_IMGS = ['hero-andrea-anderson', '360-red', 'glam-bw', 'friends', 'groomsmen', 'w-neon', 'family-party', 'quince', 'squad', 'strips']
for i, a in enumerate(site["areas"]):
    a.setdefault("image", AREA_IMGS[i % len(AREA_IMGS)])
    PATHS["area-" + a["slug"]] = {"pt": f"zonas/{a['slug']}/", "en": f"en/areas/{a['slug']}/"}

env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html"]),
                  trim_blocks=True, lstrip_blocks=True)


def schema(lang, page_key, title, desc, path, faq=None):
    url = site["url"] + "/" + path
    biz = {
        "@type": "LocalBusiness", "@id": site["url"] + "/#business", "name": site["name"],
        "url": site["url"] + "/", "email": site["email"], "image": site["url"] + "/assets/img/hero-andrea-anderson.webp",
        "logo": site["url"] + "/assets/img/logo.png", "priceRange": "€€",
        "description": UI[lang]["meta_home"],
        "address": {"@type": "PostalAddress", "addressLocality": "Lisboa", "addressRegion": "Lisboa", "addressCountry": "PT"},
        "geo": {"@type": "GeoCoordinates", "latitude": site["geo"]["lat"], "longitude": site["geo"]["lng"]},
        "areaServed": [{"@type": "City", "name": a["name"]} for a in site["areas"]],
        "sameAs": [site["instagram"], site["atlanta_site"]],
        "knowsLanguage": ["pt", "en"],
    }
    if site.get("phone_e164"):
        biz["telephone"] = site["phone_e164"]
    graph = [biz, {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc,
                   "inLanguage": "pt-PT" if lang == "pt" else "en", "isPartOf": {"@id": site["url"] + "/#business"}}]
    if faq:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["q"][lang], "acceptedAnswer": {"@type": "Answer", "text": f["a"][lang]}} for f in faq]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def render(template, lang, key, title, desc, **extra):
    path = PATHS[key][lang]
    depth = path.count("/")
    r = "../" * depth  # relative prefix back to site root

    def link(k, l=lang):
        p = PATHS[k][l]
        if PREVIEW:
            return r + p + "index.html"
        return (r + p) if (r + p) else "./"

    def T(x):
        return x[lang] if isinstance(x, dict) else x

    html = env.get_template(template).render(
        site=site, ui=UI[lang], lang=lang, other="en" if lang == "pt" else "pt", key=key, r=r, link=link, T=T,
        title=title, desc=desc, path=path, paths=PATHS, year=datetime.date.today().year,
        schema=schema(lang, key, title, desc, path, extra.get("faq_schema")), **extra)
    out = DIST / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "static", DIST)
    for lang in ("pt", "en"):
        u = UI[lang]
        render("home.html", lang, "home", u["title_home"], u["meta_home"], faq_schema=site["faq"][:5])
        render("booths.html", lang, "booths", u["title_booths"], u["meta_booths"])
        render("event.html", lang, "weddings", u["title_weddings"], u["meta_weddings"], ev="weddings")
        render("event.html", lang, "corporate", u["title_corporate"], u["meta_corporate"], ev="corporate")
        render("areas.html", lang, "areas", u["title_areas"], u["meta_areas"])
        for a in site["areas"]:
            render("area.html", lang, "area-" + a["slug"], u["title_area"].format(a=a["name"]),
                   u["meta_area"].format(a=a["name"]), area=a)
        render("faq.html", lang, "faq", u["title_faq"], u["meta_faq"], faq_schema=site["faq"])
        render("contact.html", lang, "contact", u["title_contact"], u["meta_contact"])

    # 404 lives at root, uses absolute site URL for links
    (DIST / "404.html").write_text(env.get_template("404.html").render(site=site, ui=UI["pt"]), encoding="utf-8")
    today = datetime.date.today().isoformat()
    urls = []
    for k, v in PATHS.items():
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{"pt-PT" if l == "pt" else "en"}" href="{site["url"]}/{p}"/>' for l, p in v.items())
        for l, p in v.items():
            urls.append(f'<url><loc>{site["url"]}/{p}</loc><lastmod>{today}</lastmod>{alts}</url>')
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
                                      + "".join(urls) + "</urlset>\n", encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {site['url']}/sitemap.xml\n", encoding="utf-8")
    (DIST / ".nojekyll").write_text("")
    llms = [f"# {site['name']}", "", "> " + UI["en"]["meta_home"], "", "## Pages"]
    for k, v in PATHS.items():
        llms.append(f"- {site['url']}/{v['en']} ({k}, English) · {site['url']}/{v['pt']} (Portuguese)")
    llms += ["", "## Contact", f"- Email: {site['email']}", f"- Booking form: {site['booking_url']}"]
    (DIST / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    print(f"Built {sum(1 for _ in DIST.rglob('index.html'))} pages into dist/")


if __name__ == "__main__":
    main()
