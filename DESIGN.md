# DESIGN.md · Volkova Beauty Studio (koncept webu)

## Podklady (fáze 1)
- Instagram @volkova_beauty_studio: bio „Alena Volkova | Obnova vlasů · Keratin • Nano • Botox vlasů · Trichologie • péče o pokožku hlavy · Ostrava | 10+ let praxe“.
- Ceník (story 4. 12.): logo VOLKOVA široce prostrkaným antikvovým písmem, podtitul „BEAUTY STUDIO“, řádek „HAIR • SCALP • CARE“, tenká zlatá linka, kurzívní podtitulky, svislá linka před názvem služby, béžové až šedohnědé pozadí, pruh „NOVĚ“ v barvě taupe.
- Logo „VA“ v olivově zlaté (#887F54).
- Její slova: „Nežli se pustíme do jakékoliv procedury, chci nejdříve poznat vaše vlasy…“, „Od prvních domácích pokusů v roce 2014 až po vlastní studio v Ostravě“, „Objem od kořínků, který vydrží až 4 měsíce“, „Pro objednání mi napište do zpráv“.
- Píše česky i ukrajinsky, recenze jsou převážně ukrajinské → web je hlavně ukrajinsky (výchozí UA), s přepínačem na češtinu. Volba se pamatuje v prohlížeči.
- Google profil: Nádražní 3315/19A, 702 00 Moravská Ostrava; tel. +420 776 849 842; po–so 9–19, ne zavřeno; 5,0 ★ z 31 recenzí (úryvky na webu s uvedením zdroje).
- Konkurence v Ostravě (Google: keratin vlasy Ostrava): BB Hair 4,7, Salon Princess 4,3, Zdravé Vlasy / Salon Style 5,0 a 4,8, Sabina Spencer 5,0, Vlasová klinika 4,9. Jejich weby mají telefon a otevírací dobu hned po ruce, Vlasová klinika zdůrazňuje trichologické vyšetření, Vlasy od Lucky konzultaci před první návštěvou. Z toho pro nás: telefon a hodnocení hned v úvodu, hodiny a mapa v kontaktu, nápověda k výběru procedury (u ní: začít konzultací).
- Fotky: portrét Aleny z jejího ceníku, vlasy z jejího banneru na Google (1536×1024). Fotky od klientek na Google nepoužívám (cizí autorství, obličeje).
- Chybí: fotky interiéru studia v dobrém rozlišení (na Google jsou, ale nedají se stáhnout), IČO.

## Směr (původně Taste: script, úvod předělán podle jejího banneru na přání Martiny)
Úvod vede osobní věta Aleny v čitelné velikosti mírně mimo střed, jméno studia je o kus větší, vedle věty její fotka zarovnaná s posledním řádkem. Světlý, papírový, tichý. Úplně jiný než Insta Salon (tam tmavá fotka přes celou šířku, Montserrat, růžové pilulky).

## Barvy
| Token | Hodnota | Role | Kontrast na --papir |
|---|---|---|---|
| `--papir` | #F4EEE8 | pozadí stránky (světlá část ceníku) | – |
| `--pisek` | #E7DBD1 | druhé pozadí sekcí (ceník) | – |
| `--espresso` | #33261F | text, nadpisy, tlačítko | 13.6:1 |
| `--taupe` | #725647 | vedlejší text, popisky (ztmavená taupe z pruhu NOVĚ) | 6.3:1 |
| `--zlato` | #887F54 | linky, logo „VA“, číslice nad 24 px | 3.6:1 (jen velký text a linky) |
| `--vino` | #5A2328 | akcent: štítek NOVĚ, hover odkazů (barva šatů z jejích fotek) | 10.4:1 |
| `--bila` | #FFFDFB | text na espresso a víně | 14+:1 |

Žádné přechody, žádné stíny, žádné sklo.

## Písmo (vlastní hosting, OFL)
- **Cormorant Garamond 500**: logo VOLKOVA podle jejího banneru na Google (tenké patkové verzálky, pod zlatou linkou „beauty studio“ v Jostu 300 prostrkaně, řádek KERATIN • BOTOX • NANOPLASTIKA • PÉČE O VLASY se zlatými tečkami).
- **Cinzel 400**: nadpisy sekcí (jako „CENÍK“ v jejím ceníku), VELKÁ písmena, prostrkání .18em (jako logo). Azbuka padá na Cormorant 500.
- **Cormorant Garamond italic 400**: osobní věty a podtitulky (jako kurzíva v ceníku), latinka i azbuka.
- **Jost (variabilní)**: text, ceny, ovládání; ceny `tabular-nums`. Latinka i azbuka.

Škála (poměr ~1.25): 0.8125 / 1 / 1.25 / 1.5625 / 2 / 2.75 / 3.5 rem. Text 1.0625rem, řádkování 1.6. Osobní věta v úvodu clamp(1.6rem, 2.6vw, 2.75rem), řádkování 1.2.

## Rozestupy a tvary
- Základ 8 px: 8, 16, 24, 32, 48, 64, 96, 128.
- Okraje stránky clamp(20px, 3.8vw, 96px); text max. 62ch.
- Zaoblení 0 (ostré hrany jako tištěný ceník). Tlačítka obdélník 48 px vysoký, výplň espresso.
- Opakovaný prvek podniku: svislá linka 2 px před názvem služby + tenká zlatá vodorovná linka 1 px. Nic jiného jako ozdoba.

## Komponenty
1. Proužek „Koncept webu · neoficiální návrh“.
2. Úvod podle jejího banneru z Google: fotka vlasů přes celou šířku (vypálený text odstraněn), vlevo živým textem VOLKOVA, zlatá linka, „beauty studio“, KERATIN • BOTOX • NANOPLASTIKA • PÉČE O VLASY, tlačítko „Napsat Aleně na Instagram“ a 5,0 ★ z 31 recenzí. Na mobilu fotka nahoře a text pod ní. Menu a CZ/UA v pruhu nad banerem. Její věta o konzultaci je jako citát v sekci Postup, portrét Aleny v sekci O mně.
3. Postup: konzultace napřed, tři kroky jako řádky s číslem, ne karty. Trichologická konzultace 60 min, 500 Kč, její čtyři body.
4. Ceník: tabulka délka × Keratin/Botox/Kolagen × Nanoplastika, pod ní řádky dalších služeb.
5. Novinka: příkořenový objem, velké „až 4 měsíce“, její body.
6. O mně: příběh od 2014, detailní fotka.
7. Recenze: skóre 5,0 z 31 recenzí na Google s odkazem, 4 krátké úryvky v jazyce stránky, poznámka o zdroji.
8. Kontakt: objednání do zpráv na Instagramu nebo telefonem, adresa s odkazem do map, otevírací doba.
9. Patička: provozovatel a IČO k doplnění, zdroj fotek.
10. Mobil: spodní lišta „Napsat Aleně“ po odscrollování úvodu.

## Pohyb (Emil)
Jediný záměrný efekt: zlatá linka pod jménem se při načtení vykreslí zleva (scaleX, 600 ms, ease-out). Hover odkazů 150 ms barva. Stisk tlačítka scale .98, 120 ms. Nic se nevynořuje při scrollu. `prefers-reduced-motion` vše vypíná.

## Přístupnost
Kontrast textu ≥ 4.5:1, zlato jen na linky a text ≥ 24 px. Fokus: 2 px obrys espresso s odsazením 3 px. Dotykové cíle ≥ 44 px. `lang` na přepínaných blocích (cs / uk).

## SEO a jazyky
- Dvě samostatné stránky: `/volkova/` ukrajinsky (hlavní, x-default) a `/volkova/cs/` česky. Každá má vlastní title, description, canonical, og:locale a JSON-LD HairSalon (adresa, GPS, otevírací doba, telefon, služby, Instagram).
- Obě se odkazují přes `hreflang` (uk, cs, x-default); přepínač UA | CZ jsou obyčejné odkazy. `sitemap.xml` s jazykovými alternativami a `robots.txt`.
- Do schválení Alenou je na obou stránkách `noindex, nofollow`. Při spuštění: v `_zdroj/build.py` dát `INDEX = True` (a případně `BASE` na vlastní doménu), spustit `python3 build.py ..` a přidat web do Google Search Console + odkaz na web do Google profilu.
- Zdroj: `_zdroj/src.html` (obě řeči v jednom souboru), stránky se z něj generují skriptem `_zdroj/build.py`.

## Galerie před a po
Sekce `#galerie` je připravená. Bez fotek ukazuje štítek „k doplnění“. Fotky (ideálně 800×1000, stejný úhel a světlo) dát do `img/galerie/` a do `GALERIE` v `_zdroj/build.py` zapsat dvojice `("x-pred.jpg","x-po.jpg","popis česky","опис українською")`. Po sestavení se galerie zobrazí (na mobilu jako vodorovný posun) a do menu přibude odkaz „Před a po / До і після“.
