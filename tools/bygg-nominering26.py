#!/usr/bin/env python3
"""Bygger site/nominering26.html. Kör: python3 tools/bygg-nominering26.py site

Fyll i poll-länken (fjärde fältet i KAT) när pollerna finns i Discord.
"""
import html, re, sys
from pathlib import Path
SITE = Path(sys.argv[1])
src = (SITE / "hackathon.html").read_text(encoding="utf-8")
head_css = src[src.index("<style>")+7:src.index("/* läskolumn")]
foot_css = src[src.index("/* footer:start */"):src.index("/* footer:slut */")+len("/* footer:slut */")]
footer = src[src.index("<!-- footer:start -->"):src.index("<!-- footer:slut -->")+len("<!-- footer:slut -->")]
DISCORD = "https://discord.gg/ZbV4qB34um"
SVG = re.search(r'<svg viewBox="0 0 127 96">.*?</svg>', src).group(0)

# Poll-länkar per kategori. Tom = länken går till Discord-inbjudan tills pollen finns.
KAT = [
 ("medlem","Medlem","Personen som gjort mest för andra i communityn i år.","",
   ["frasse","Jaw_b","mr.smith","x3r081"]),
 ("hjalpreda","Hjälpreda","Den som oftast hjälper till när någon kör fast.","",
   ["Jaw_b","frasse","nomadSWE","x3r081"]),
 ("advisor","Advisor","Personen vars råd räddade någon annans projekt.","",
   ["hannes","WhiteRhino","wezter","nomadSWE","Jaw_b"]),
 ("utveckling","Utveckling","Den som gått längst i år, från första prompten till något som körs.","",
   ["frasse","bromso","BizSNI","x3r081"]),
 ("darkhorse","Darkhorse","Den ingen räknade med, som plötsligt levererade.","",
   ["jojomondag","Sundberg","kevin k","MC.P"]),
 ("nykomling","Nykomling","Ny i communityn i år och började bygga direkt.","",
   ["Elrelith","jojomondag","Marlene"]),
 ("projekt","Projekt","Det bästa som byggts i communityn i år.","",
   ["Cute-Strike","Klown","Objara|Klingen","Orchestrator|Kevin K"]),
 ("gubben","Gubben i lådan","Det mest oväntade i år. En person, ett projekt eller ett ögonblick.","",
   ["Klown","Cicely","Island ML","Snus1","HP|Snowman"]),
]

def slug(s):
    s = s.lower().replace("å","a").replace("ä","a").replace("ö","o")
    return re.sub(r"[^a-z0-9]+","-",s).strip("-")

nav = "\n".join(f'    <a href="#{k}"><span>{i:02d}</span>{html.escape(t)}</a>' for i,(k,t,_,_,_) in enumerate(KAT,1))
sek = []
for i,(k,t,d,poll,noms) in enumerate(KAT,1):
    href = poll or DISCORD
    rader = []
    for n in noms:
        namn, _, av = n.partition("|")
        nid = f"{k}-{slug(namn)}"
        under = f'<span class="nb">av {html.escape(av)}</span>' if av else ""
        rader.append(f'''      <li class="nom" id="{nid}">
        <a class="nn" href="#{nid}" aria-label="Länk till {html.escape(namn)} i {html.escape(t)}">{html.escape(namn)}</a>{under}
        <a class="vbtn" href="{href}" rel="noopener" data-kategori="{k}">{SVG}<span>Rösta</span><i aria-hidden="true">→</i></a>
      </li>''')
    sek.append(f'''  <section class="kat" id="{k}" aria-labelledby="{k}-h">
    <div class="kh">
      <span class="kn">{i:02d}</span>
      <div>
        <h2 id="{k}-h">{html.escape(t)}</h2>
        <p class="kd">{html.escape(d)}</p>
      </div>
    </div>
    <ul class="noms">
{chr(10).join(rader)}
    </ul>
  </section>''')

TITEL = "Årets OpenSverige 2026: rösta på de nominerade | opensverige"
BESK = "Communityn har nominerat. Nu röstar vi i Discord. Åtta priser, en röst per pris och person."
CSS = head_css + """
/* nominering26 */
.nom26{max-width:820px;margin:0 auto;padding:34px var(--gut) 40px}
@media(min-width:860px){.nom26{padding:64px var(--gut) 40px}}
.kicker{font-family:var(--mono);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}
.hero h1{font-size:clamp(38px,10vw,76px);font-weight:600;letter-spacing:-.05em;line-height:.98;margin-top:16px}
.hero h1 em{display:block;font-family:var(--serif);font-style:italic;font-weight:400;letter-spacing:-.02em;color:var(--accent)}
.hero .intro{font-size:18px;line-height:1.55;color:var(--muted);margin-top:22px;max-width:52ch}
@media(min-width:640px){.hero .intro{font-size:20px}}
.hero .cta{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:26px}
.dbtn{display:inline-flex;align-items:center;gap:8px;height:42px;padding:0 16px;border-radius:3px;background:var(--discord);
  color:#fff;font-size:15px;font-weight:600;text-decoration:none;transition:background var(--t)}
.dbtn svg{width:18px;height:18px;fill:currentColor}
.dbtn:hover{background:#4752c4}
.hero .not{font-family:var(--mono);font-size:11px;color:var(--faint);line-height:1.5}
.regler{list-style:none;margin-top:34px;border-top:1px solid var(--hair)}
.regler li{display:flex;gap:14px;padding:11px 0;border-bottom:1px solid var(--hair);font-size:15.5px;color:var(--body);line-height:1.5}
.regler li span{font-family:var(--mono);font-size:10px;letter-spacing:.13em;text-transform:uppercase;color:var(--faint);min-width:84px;padding-top:3px}
.knav{position:sticky;top:52px;z-index:60;margin:40px calc(var(--gut)*-1) 0;padding:10px var(--gut);display:flex;gap:6px;overflow-x:auto;
  background:rgba(251,250,247,.92);backdrop-filter:blur(14px);border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);
  scrollbar-width:none;-webkit-overflow-scrolling:touch}
.knav::-webkit-scrollbar{display:none}
.knav a{flex:none;display:inline-flex;gap:6px;align-items:center;height:30px;padding:0 10px;border:1px solid var(--hair);border-radius:2px;
  font-size:13.5px;text-decoration:none;color:var(--body);background:var(--surface);transition:border-color var(--t),color var(--t)}
.knav a span{font-family:var(--mono);font-size:10px;color:var(--faint)}
.knav a:hover{border-color:var(--ink);color:var(--ink)}
.kat{margin-top:58px;scroll-margin-top:110px}
.kh{display:flex;gap:16px;align-items:flex-start}
.kh .kn{font-family:var(--mono);font-size:12px;color:var(--accent);padding-top:10px;min-width:22px}
.kat h2{font-size:clamp(28px,6.4vw,40px);font-weight:600;letter-spacing:-.04em;line-height:1.05}
.kat .kd{font-family:var(--serif);font-style:italic;font-size:21px;line-height:1.3;color:var(--muted);margin-top:6px;max-width:40ch}
@media(min-width:640px){.kat .kd{font-size:24px}}
.noms{list-style:none;margin-top:20px;border-top:1px solid var(--ink)}
.nom{display:flex;align-items:center;flex-wrap:wrap;gap:4px 14px;padding:14px 0 14px 0;border-bottom:1px solid var(--hair);
  scroll-margin-top:130px;transition:background var(--t),padding-left var(--t)}
.nom .nn{font-size:20px;font-weight:600;letter-spacing:-.025em;text-decoration:none;color:var(--ink);transition:color var(--t);word-break:break-word}
@media(min-width:640px){.nom .nn{font-size:23px}}
.nom .nn::before{content:"@";color:var(--faint);font-weight:400;margin-right:1px}
#projekt .nom .nn::before,#gubben .nom .nn::before{content:none}
.nom .nn:hover{color:var(--accent)}
.nom .nb{font-family:var(--mono);font-size:11px;color:var(--faint);letter-spacing:.02em}
.vbtn{margin-left:auto;display:inline-flex;align-items:center;gap:7px;height:36px;padding:0 13px;border-radius:3px;
  background:var(--discord);color:#fff;font-size:14px;font-weight:600;text-decoration:none;flex:none;transition:background var(--t),gap var(--t)}
.vbtn svg{width:16px;height:16px;fill:currentColor}
.vbtn i{font-style:normal;transition:transform var(--t)}
.vbtn:hover{background:#4752c4}
.vbtn:hover i{transform:translateX(3px)}
.vbtn:focus-visible,.nn:focus-visible,.knav a:focus-visible,.dbtn:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.nom:target{background:#fff;padding-left:12px;box-shadow:inset 2px 0 0 var(--accent)}
.nom:target .nn{color:var(--accent)}
.slut{margin-top:72px;padding-top:30px;border-top:1px solid var(--hair)}
.slut p{font-family:var(--serif);font-style:italic;font-size:26px;line-height:1.3;max-width:30ch}
.slut .cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.ghost{display:inline-flex;align-items:center;height:42px;padding:0 16px;border-radius:3px;border:1px solid var(--hair);
  font-size:15px;font-weight:600;text-decoration:none;transition:border-color var(--t)}
.ghost:hover{border-color:var(--ink)}
@media(prefers-reduced-motion:reduce){*{transition:none!important}html{scroll-behavior:auto}}
""" + foot_css

page = f'''<!doctype html><html lang="sv"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{TITEL}</title>
<meta name="description" content="{BESK}">
<link rel="canonical" href="https://opensverige.se/nominering26">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#fbfaf7">
<meta name="author" content="opensverige">
<meta property="og:type" content="website">
<meta property="og:site_name" content="opensverige">
<meta property="og:locale" content="sv_SE">
<meta property="og:title" content="Årets OpenSverige 2026. Rösta nu.">
<meta property="og:description" content="{BESK}">
<meta property="og:url" content="https://opensverige.se/nominering26">
<meta property="og:image" content="https://opensverige.se/assets/og-bygg-skiten.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="opensverige: Bygg skiten. En hand håller en röd kräfta.">
<meta property="og:image:type" content="image/jpeg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Årets OpenSverige 2026. Rösta nu.">
<meta name="twitter:description" content="{BESK}">
<meta name="twitter:image" content="https://opensverige.se/assets/og-bygg-skiten.jpg">
<link rel="icon" href="/favicon/favicon.ico" sizes="32x32">
<link rel="icon" type="image/png" href="/favicon/favicon-96x96.png" sizes="96x96">
<link rel="apple-touch-icon" href="/favicon/apple-touch-icon.png">
<link rel="manifest" href="/favicon/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:ital,wght@0,400..700;1,400..700&family=JetBrains+Mono:wght@400;500&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{CSS}
</style>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "WebPage",
      "@id": "https://opensverige.se/nominering26#webpage",
      "url": "https://opensverige.se/nominering26",
      "name": "{TITEL}",
      "description": "{BESK}",
      "inLanguage": "sv-SE",
      "isPartOf": {{ "@id": "https://opensverige.se/#website" }}
    }},
    {{
      "@type": "BreadcrumbList",
      "@id": "https://opensverige.se/nominering26#breadcrumb",
      "itemListElement": [
        {{ "@type": "ListItem", "position": 1, "name": "Start", "item": "https://opensverige.se/" }},
        {{ "@type": "ListItem", "position": 2, "name": "Årets OpenSverige 2026", "item": "https://opensverige.se/nominering26" }}
      ]
    }}
  ]
}}
</script>
</head><body>
<header class="top">
  <a class="back" href="/">← opensverige</a>
  <span class="rt">Röstningen pågår</span>
</header>

<main class="nom26">
  <div class="hero">
    <div class="kicker">Årets OpenSverige 2026</div>
    <h1>Ni nominerade.<em>Nu röstar vi.</em></h1>
    <p class="intro">Åtta priser. En röst per pris. Klicka Rösta vid den du vill se vinna.
    Rösterna läggs i Discord.</p>
    <div class="cta">
      <a class="dbtn" href="{DISCORD}" rel="noopener">{SVG}Gå med i Discord</a>
      <span class="not">Inte med än? Gå med först,<br>sen funkar röstknapparna.</span>
    </div>
    <ul class="regler">
      <li><span>Röst</span>En per pris. Rösterna är anonyma.</li>
      <li><span>Vem</span>Alla i opensverige-Discorden får rösta.</li>
      <li><span>Dela</span>Nominerad? Klicka på ditt namn och dela länken.</li>
    </ul>
  </div>

  <nav class="knav" aria-label="Priser">
{nav}
  </nav>

{chr(10).join(sek)}

  <div class="slut">
    <p>Det här är vad communityn byggt i år. Bygg mer nästa år.</p>
    <div class="cta">
      <a class="dbtn" href="{DISCORD}" rel="noopener">{SVG}Gå med i Discord</a>
      <a class="ghost" href="/showcase">Se vad som byggts →</a>
    </div>
  </div>
</main>
{footer}
</body></html>
'''
(SITE / "nominering26.html").write_text(page, encoding="utf-8")
print("ok", len(page))
