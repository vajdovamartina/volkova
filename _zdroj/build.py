# Sestaví dvě jazykové stránky z dvojjazyčného zdroje src.html
import re, json, sys
from bs4 import BeautifulSoup
BASE = "https://vajdovamartina.github.io/volkova/"   # při spuštění na vlastní doméně změnit
INDEX = False                                         # po schválení Alenou přepnout na True
OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
# Galerie před a po: soubory dát do img/galerie/, jeden řádek na dvojici.
# ("soubor-pred.jpg", "soubor-po.jpg", "popis česky", "popис українською")
GALERIE = []
import os as _os
if _os.environ.get("DEMO_GALERIE"):
    GALERIE = [(f"demo{i}-pred.jpg", f"demo{i}-po.jpg", c, u) for i,(c,u) in enumerate([("Keratin, 50 cm","Кератин, 50 см"),("Nanoplastika, 60 cm","Нанопластика, 60 см"),("Studená rekonstrukce","Холодне відновлення"),("Příkořenový objem","Прикореневий об'єм")],1)]
GM = "https://www.google.com/maps/search/?api=1&query=VOLKOVA%20beauty%20studio%2C%20N%C3%A1dra%C5%BEn%C3%AD%203315%2F19A%2C%20Ostrava&query_place_id=ChIJS1pSTvjjE0cRSNUQWe0-EKw"
src = open(__import__("os").path.join(__import__("os").path.dirname(__file__) or ".","src.html"), encoding="utf-8").read()

T = {
 "uk": dict(url=BASE, title="Кератин і відновлення волосся Острава | Volkova Beauty Studio",
   desc="Альона Волкова, Острава: кератин, нанопластика, ботокс волосся, прикореневий об'єм і трихологічна консультація. Ціни за довжиною волосся. 5,0 ★ у Google.",
   og="Volkova Beauty Studio · кератин і відновлення волосся в Остраві", locale="uk_UA", alt_locale="cs_CZ",
   nav="Головне меню", lang_group="Мова", banner="Довге гладке блискуче волосся", alena="Альона Волкова",
   svc=["Кератин","Нанопластика","Ботокс волосся","Холодне відновлення","Прикореневий об'єм","Трихологічна консультація"]),
 "cs": dict(url=BASE+"cs/", title="Keratin a obnova vlasů Ostrava | Volkova Beauty Studio",
   desc="Alena Volkova, Ostrava: keratin, nanoplastika, botox vlasů, objem od kořínků a trichologická konzultace. Ceník podle délky vlasů. Hodnocení 5,0 na Google.",
   og="Volkova Beauty Studio · keratin a obnova vlasů v Ostravě", locale="cs_CZ", alt_locale="uk_UA",
   nav="Hlavní menu", lang_group="Jazyk", banner="Dlouhé hladké lesklé vlasy", alena="Alena Volkova",
   svc=["Keratin","Nanoplastika","Botox vlasů","Studená rekonstrukce","Příkořenový objem","Trichologická konzultace"]),
}

def head(l, pre):
    t = T[l]
    ld = {"@context":"https://schema.org","@type":"HairSalon","@id":BASE+"#studio","name":"Volkova Beauty Studio",
      "url":t["url"],"inLanguage":l,"image":BASE+"img/og.jpg","logo":BASE+"img/favicon.svg",
      "telephone":"+420776849842","priceRange":"300–3000 Kč","currenciesAccepted":"CZK",
      "founder":{"@type":"Person","name":"Alena Volkova"},
      "address":{"@type":"PostalAddress","streetAddress":"Nádražní 3315/19A","postalCode":"702 00","addressLocality":"Ostrava","addressRegion":"Moravskoslezský kraj","addressCountry":"CZ"},
      "geo":{"@type":"GeoCoordinates","latitude":49.8357254,"longitude":18.2862516},
      "hasMap":GM,
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"09:00","closes":"19:00"}],
      "sameAs":["https://www.instagram.com/volkova_beauty_studio/"],
      "knowsLanguage":["uk","cs"],
      "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n}} for n in t["svc"]]}
    robots = "index, follow, max-image-preview:large" if INDEX else "noindex, nofollow"
    return f'''<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{t["url"]}">
<link rel="alternate" hreflang="uk" href="{BASE}">
<link rel="alternate" hreflang="cs" href="{BASE}cs/">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Volkova Beauty Studio">
<meta property="og:title" content="{t["og"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:url" content="{t["url"]}">
<meta property="og:image" content="{BASE}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:locale:alternate" content="{t["alt_locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4EEE8">
<meta name="geo.region" content="CZ-80">
<meta name="geo.placename" content="Ostrava">
<link rel="icon" href="{pre}img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}fonts/jost-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>'''

for l in ("uk","cs"):
    other = "cs" if l=="uk" else "uk"
    pre = "" if l=="uk" else "../"
    t = T[l]
    s = src
    # hlavička
    s = re.sub(r"<title>.*?</script>", lambda m: head(l, pre), s, count=1, flags=re.S)
    s = s.replace('<html lang="uk" data-l="uk">', f'<html lang="{l}" data-l="{l}">')
    # cesty k souborům
    if pre:
        s = re.sub(r'(url\(|src="|href=")((?:img|fonts)/)', lambda m: m.group(1)+pre+m.group(2), s)
    # starý přepínač a skript s localStorage pryč
    s = re.sub(r"<script>document\.documentElement\.classList\.add\('js'\);.*?</script>", "<script>document.documentElement.classList.add('js')</script>", s, count=1, flags=re.S)
    s = re.sub(r"  function nastav\(l\)\{.*?document\.querySelectorAll\('\[data-jazyk\]'\)\.forEach\(function\(b\)\{b\.addEventListener.*?\n", "", s, count=1, flags=re.S)
    sw = (f'<nav class="jazyk" aria-label="{t["lang_group"]}">'
          f'<a href="{"./" if l=="uk" else "../"}" hreflang="uk" lang="uk"{" aria-current=\"page\"" if l=="uk" else ""}>UA</a>'
          f'<a href="{"cs/" if l=="uk" else "./"}" hreflang="cs" lang="cs"{" aria-current=\"page\"" if l=="cs" else ""}>CZ</a></nav>')
    s = re.sub(r'<span class="jazyk".*?</span>', sw, s, count=1, flags=re.S)
    s = s.replace('aria-label="Hlavní menu"', f'aria-label="{t["nav"]}"')
    s = s.replace('aria-label="Dlouhé hladké lesklé vlasy"', f'aria-label="{t["banner"]}"')
    s = s.replace('alt="Alena Volkova"', f'alt="{t["alena"]}"')
    s = s.replace('html[data-l="cs"] [lang="uk"],html[data-l="uk"] [lang="cs"]:not(html){display:none!important}\n','')
    soup = BeautifulSoup(s, "html.parser")
    box = soup.select_one("[data-galerie]")
    if GALERIE:
        lab = ("до","після") if l=="uk" else ("před","po")
        html_p = "".join(f'<figure class="par"><div class="dvojice"><div><img src="{pre}img/galerie/{a}" alt="{lab[0]}: {u if l=='uk' else c}" loading="lazy" width="800" height="1000"><span>{lab[0]}</span></div><div><img src="{pre}img/galerie/{b_}" alt="{lab[1]}: {u if l=='uk' else c}" loading="lazy" width="800" height="1000"><span>{lab[1]}</span></div></div><figcaption>{u if l=='uk' else c}</figcaption></figure>' for a,b_,c,u in GALERIE)
        box.append(BeautifulSoup(html_p, "html.parser"))
        del box["data-galerie"]
        soup.select_one(".galerie-prazdna").decompose()
        nav = soup.select_one(".menu a[href='#cenik']")
        nav.insert_after(BeautifulSoup(f' <a href="#galerie">{"До і після" if l=="uk" else "Před a po"}</a>', "html.parser"))
    else:
        box.decompose()
    for el in soup.select(f'body [lang="{other}"]'):
        if (el.name == "a" and el.get("hreflang")) or el.has_attr("data-keep"):  # přepínač a cizojazyčné citace nechat
            continue
        el.decompose()
    # zbylé lang="l" uvnitř body jsou zbytečné, ale neškodí; odstranit kvůli čistotě
    for el in soup.select(f'body [lang="{l}"]'):
        if el.name == "a" and el.get("hreflang"): continue
        del el["lang"]
    for el in soup.select("[data-keep]"): del el["data-keep"]
    out = str(soup)
    import os
    d = OUT if l=="uk" else os.path.join(OUT,"cs")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d,"index.html"),"w",encoding="utf-8").write(out)

open(f"{OUT}/sitemap.xml","w",encoding="utf-8").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url><loc>{BASE}</loc>
    <xhtml:link rel="alternate" hreflang="uk" href="{BASE}"/>
    <xhtml:link rel="alternate" hreflang="cs" href="{BASE}cs/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}"/></url>
  <url><loc>{BASE}cs/</loc>
    <xhtml:link rel="alternate" hreflang="uk" href="{BASE}"/>
    <xhtml:link rel="alternate" hreflang="cs" href="{BASE}cs/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}"/></url>
</urlset>
''')
open(f"{OUT}/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
print("ok")
