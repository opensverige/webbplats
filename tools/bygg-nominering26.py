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
 ("medlem","Medlem","Personen som gjort mest för andra i communityn i år.","https://discord.com/channels/1466847548864987289/1579397392585990194/1579398604202844282",
   ["frasse","Jaw_b","x3r0","mr.smith"]),
 ("hjalpreda","Hjälpreda","Den som oftast hjälper till när någon kör fast.","https://discord.com/channels/1466847548864987289/1579397392585990194/1579398880129192011",
   ["Jaw_b","frasse","x3r0","nomadSWE"]),
 ("advisor","Advisor","Personen vars råd räddade någon annans projekt.","https://discord.com/channels/1466847548864987289/1579397392585990194/1579399213484220479",
   ["hannes","WhiteRhino","wezter","nomadSWE","Jaw_b"]),
 ("utveckling","Utveckling","Den som gått längst i år, från första prompten till något som körs.","https://discord.com/channels/1466847548864987289/1579397392585990194/1579399513297256559",
   ["frasse","lennykenny","bromso","BizSNI","x3r0"]),
 ("darkhorse","Darkhorse","Den ingen räknade med, som plötsligt levererade.","https://discord.com/channels/1466847548864987289/1579397392585990194/1579402723537981461",
   ["jojomondag","Sundberg","kevin k","MC.P"]),
 ("nykomling","Nykomling","Ny i communityn i år och började bygga direkt.","https://discord.com/channels/1466847548864987289/1579397392585990194/1579403248434020447",
   ["Elrelith","jojomondag","Jimmy76","klown"]),
 ("projekt","Projekt","Det bästa som byggts i communityn i år.","https://discord.com/channels/1466847548864987289/1579397392585990194/1579405297296875702",
   ["Cute-Strike","Klown","Objara|Klingen","Orchestrator|Kevin K","Tabula|DolphineBanan"]),
 ("gubben","Gubben i lådan","Det mest oväntade i år. En person, ett projekt eller ett ögonblick.","https://discord.com/channels/1466847548864987289/1579397392585990194/1579405629666099262",
   ["Klown","Cicely","Snus1","HP|Snowman"]),
]

# Animerade glyfer: tecknen bläddras i ordning, ett steg i taget.
GLYF = {
 "medlem": "✦✧✶✷✸✹",
 "hjalpreda": "◐◓◑◒",
 "advisor": "◜◝◞◟",
 "utveckling": "▁▂▃▄▅▆▇█",
 "darkhorse": "⠁⠃⠇⡇⣇⣧⣷⣿",
 "nykomling": "·∙•●•∙",
 "projekt": "▖▘▝▗",
 "gubben": "▢▢▣✺",
}

def glyf(k, d=None):
    t = GLYF[k]
    d = d or len(t) * 0.32
    inner = "".join(f"<b>{c}</b>" for c in t)
    return f'<span class="g" aria-hidden="true" style="--n:{len(t)};--d:{d:.2f}s"><span>{inner}</span></span>'

def slug(s):
    s = s.lower().replace("å","a").replace("ä","a").replace("ö","o")
    return re.sub(r"[^a-z0-9]+","-",s).strip("-")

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
        <a class="vbtn" href="{href}" rel="noopener" data-kategori="{k}" aria-label="Rösta på {html.escape(namn)} i Discord">{SVG}Rösta</a>
      </li>''')
    sek.append(f'''  <section class="kat" id="{k}" aria-labelledby="{k}-h">
    <div class="kh">{glyf(k)}<span class="kn">{i:02d}</span><h2 id="{k}-h">{html.escape(t)}</h2></div>
    <p class="kd">{html.escape(d)}</p>
    <ul class="noms">
{chr(10).join(rader)}
    </ul>
  </section>''')

rad_glyfer = "".join(glyf(k) for k in GLYF)

TITEL = "Årets OpenSverige 2026: rösta på de nominerade | opensverige"
BESK = "Communityn har nominerat. Nu röstar vi i Discord. Åtta priser, en röst per pris och person."
CSS = head_css + """
/* nominering26 */
.nom26{max-width:1120px;margin:0 auto;padding:28px var(--gut) 30px}
@media(min-width:860px){.nom26{padding:52px var(--gut) 30px}}
.kicker{display:flex;align-items:center;gap:12px;font-family:var(--mono);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}
.rg{display:inline-flex;gap:5px;font-size:14px;letter-spacing:0}
.hero h1{font-size:clamp(34px,7.6vw,62px);font-weight:600;letter-spacing:-.05em;line-height:.98;margin-top:14px}
.hero h1 em{display:block;font-family:var(--serif);font-style:italic;font-weight:400;letter-spacing:-.02em;color:var(--accent)}
.hero .intro{font-size:17px;line-height:1.5;color:var(--muted);margin-top:14px;max-width:56ch}
@media(min-width:640px){.hero .intro{font-size:18.5px}.hero h1 em{display:inline}}
.hero .cta{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin-top:18px}
.dbtn{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 15px;border-radius:3px;background:var(--discord);
  color:#fff;font-size:14.5px;font-weight:600;text-decoration:none;transition:background var(--t)}
.dbtn svg{width:18px;height:18px;fill:currentColor}
.dbtn:hover{background:#4752c4}
.hero .not{font-family:var(--mono);font-size:11px;color:var(--faint);line-height:1.5}
.regel{margin-top:16px;font-family:var(--mono);font-size:11px;letter-spacing:.04em;color:var(--muted);line-height:1.7}
.regel b{color:var(--accent);font-weight:400;margin:0 6px}

/* glyf: en kolumn tecken som stegas fram */
.g{display:inline-block;width:1.15em;height:1em;line-height:1;overflow:hidden;text-align:center;vertical-align:-.12em;color:var(--accent)}
.g>span{display:flex;flex-direction:column;animation:gl var(--d) steps(var(--n)) infinite}
.g b{display:block;height:1em;line-height:1;font-weight:400}
@keyframes gl{to{transform:translateY(calc(var(--n) * -1em))}}

.kats{display:grid;gap:12px;margin-top:30px}
@media(min-width:720px){.kats{grid-template-columns:1fr 1fr;gap:14px}}
.kat{background:var(--surface);border:1px solid var(--hair);border-radius:3px;padding:16px 16px 6px;scroll-margin-top:66px;
  transition:border-color var(--t)}
.kat:hover{border-color:#cfcbc3}
.kh{display:flex;align-items:baseline;gap:9px}
.kh .g{font-size:20px}
.kh .kn{font-family:var(--mono);font-size:10.5px;color:var(--faint)}
.kat h2{font-size:22px;font-weight:600;letter-spacing:-.035em;line-height:1.1}
.kat .kd{font-family:var(--serif);font-style:italic;font-size:17px;line-height:1.3;color:var(--muted);margin-top:4px}
.noms{list-style:none;margin-top:10px}
.nom{display:flex;align-items:center;gap:4px 10px;min-height:44px;padding:4px 0;border-top:1px dashed var(--hair);
  scroll-margin-top:90px;transition:background var(--t),padding var(--t)}
.nom .nn{font-size:16.5px;font-weight:600;letter-spacing:-.02em;text-decoration:none;color:var(--ink);transition:color var(--t);
  min-width:0;overflow-wrap:anywhere}
.nom .nn::before{content:"@";color:var(--faint);font-weight:400}
#projekt .nom .nn::before,#gubben .nom .nn::before{content:none}
.nom .nn:hover{color:var(--accent)}
.nom .nb{font-family:var(--mono);font-size:10.5px;color:var(--faint);white-space:nowrap}
.vbtn{margin-left:auto;display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 10px;border-radius:3px;
  background:var(--discord);color:#fff;font-size:13px;font-weight:600;text-decoration:none;flex:none;transition:background var(--t),padding var(--t)}
.vbtn svg{width:14px;height:14px;fill:currentColor}
.vbtn::after{content:"→";transition:transform var(--t)}
.vbtn:hover{background:#4752c4}
.vbtn:hover::after{transform:translateX(3px)}
.vbtn:focus-visible,.nn:focus-visible,.dbtn:focus-visible,.ghost:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.nom:target{background:#fdf3ef;margin:0 -16px;padding:4px 16px;box-shadow:inset 2px 0 0 var(--accent)}
.nom:target .nn{color:var(--accent)}
.wrap{position:relative;overflow:hidden;text-decoration:none;margin-top:44px;display:grid;grid-template-columns:minmax(0,1fr);gap:22px;
  padding:28px 24px;border-radius:8px;background:var(--accent);color:#fff;
  transition:transform 280ms cubic-bezier(.16,1,.3,1),box-shadow 280ms cubic-bezier(.16,1,.3,1)}
.wrap:hover{transform:translateY(-3px);box-shadow:0 24px 50px -22px rgba(120,24,0,.6)}
.wrap *{text-decoration:none}
.wrap .wk{display:inline-flex;align-items:center;gap:8px;font-family:var(--mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:#fff}
.wrap .wk i{font-style:normal;background:#fff;color:var(--accent);padding:3px 7px;border-radius:3px;font-weight:700;letter-spacing:.08em}
.wrap h2{margin-top:12px;font-size:clamp(32px,6vw,52px);font-weight:600;letter-spacing:-.045em;line-height:1;color:#fff}
.wrap h2 em{font-family:var(--serif);font-style:italic;font-weight:400;letter-spacing:-.02em}
.wrap p{margin-top:12px;font-size:17px;line-height:1.45;color:#fff;max-width:34ch}
.wrap .wb{margin-top:20px;display:inline-flex;align-items:center;gap:10px;height:48px;padding:0 20px;border-radius:4px;background:#fff;color:var(--ink);
  font-size:16px;font-weight:600;white-space:nowrap;transition:gap 280ms cubic-bezier(.16,1,.3,1)}
.wrap:hover .wb{gap:16px}
.wrap .wb i{font-style:normal;color:var(--accent)}
.art{position:relative;height:190px;margin:-6px -24px -28px}
.art .eq{position:absolute;left:24px;right:24px;bottom:0;display:flex;align-items:flex-end;gap:6px;height:150px}
.eq span{flex:1;background:#fff;border-radius:2px 2px 0 0;opacity:.16;transform-origin:bottom;
  height:100%;transform:scaleY(var(--h));animation:eq 1.8s cubic-bezier(.16,1,.3,1) infinite alternate;animation-delay:var(--dl)}
.eq span:nth-child(3n){opacity:.08}
@keyframes eq{from{transform:scaleY(var(--h))}to{transform:scaleY(calc(var(--h) * .35 + .1))}}
.art img{position:absolute;right:18px;bottom:-70px;width:180px;height:auto;transform:rotate(-6deg);transform-origin:bottom center;
  filter:drop-shadow(0 18px 24px rgba(40,6,0,.45));transition:transform 400ms cubic-bezier(.16,1,.3,1)}
.wrap:hover .art img{transform:rotate(-2deg) translateY(-8px)}
@media(min-width:760px){.wrap{grid-template-columns:minmax(0,1fr) 320px;align-items:stretch;padding:40px 36px}
  .art{height:auto;margin:-40px -36px -40px 0}
  .art .eq{left:0;right:36px;height:78%}
  .art img{right:40px;bottom:-110px;width:270px}}
@media(prefers-reduced-motion:reduce){.eq span{animation:none}}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.slut{margin-top:28px;padding-top:24px;border-top:1px solid var(--hair);display:flex;flex-wrap:wrap;gap:14px 24px;align-items:center}
.slut p{font-family:var(--serif);font-style:italic;font-size:24px;line-height:1.25;flex:1;min-width:240px}
.slut .cta{display:flex;flex-wrap:wrap;gap:10px}
.ghost{display:inline-flex;align-items:center;height:40px;padding:0 15px;border-radius:3px;border:1px solid var(--hair);
  font-size:14.5px;font-weight:600;text-decoration:none;transition:border-color var(--t)}
.ghost:hover{border-color:var(--ink)}
.sfoot{margin-top:56px}
@media(prefers-reduced-motion:reduce){*{transition:none!important}html{scroll-behavior:auto}.g>span{animation:none}}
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
    <div class="kicker">Årets OpenSverige 2026 <span class="rg">{rad_glyfer}</span></div>
    <h1>Ni nominerade. <em>Nu röstar vi.</em></h1>
    <p class="intro">Åtta priser. Klicka Rösta vid den du vill se vinna.</p>
    <div class="cta">
      <a class="dbtn" href="{DISCORD}" rel="noopener">{SVG}Gå med i Discord</a>
      <span class="not">Inte med än? Gå med först,<br>sen funkar röstknapparna.</span>
    </div>
    <p class="regel">En röst per pris<b>/</b>anonymt<b>/</b>bara Discord-medlemmar<b>/</b>färre än sex röster? då delas priset inte ut<b>/</b>nominerad? klicka ditt namn och dela länken</p>
  </div>

  <div class="kats">
{chr(10).join(sek)}
  </div>

  <a class="wrap" href="https://wrapped.opensverige.se" target="_blank" rel="noopener">
    <div>
      <span class="wk"><i>Nytt</i> OpenSverige Wrapped 2026</span>
      <h2>Ditt år. <em>Som film.</em></h2>
      <p>Dina byggen och samtal på Discord, klippta till en personlig årsfilm.</p>
      <span class="wb">Avslöja mitt 2026 <i aria-hidden="true">↗</i><span class="vh">, öppnas i ny flik</span></span>
    </div>
    <div class="art" aria-hidden="true">
      <div class="eq"><span style="--h:0.35;--dl:-0.00s"></span><span style="--h:0.6;--dl:-0.27s"></span><span style="--h:0.45;--dl:-0.54s"></span><span style="--h:0.8;--dl:-0.81s"></span><span style="--h:0.55;--dl:-1.08s"></span><span style="--h:1;--dl:-1.35s"></span><span style="--h:0.7;--dl:-1.62s"></span><span style="--h:0.9;--dl:-1.89s"></span><span style="--h:0.5;--dl:-2.16s"></span><span style="--h:0.75;--dl:-2.43s"></span><span style="--h:0.4;--dl:-2.70s"></span><span style="--h:0.65;--dl:-2.97s"></span></div>
      <img src="/assets/hand.webp" alt="" width="620" height="863" loading="lazy" decoding="async">
    </div>
  </a>

  <div class="slut">
    <p>Det här är vad communityn byggt i år.</p>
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
