"""Maakt van inhoud.json de pagina roadmap-wbso-2027.html in DZT-style.

Gebruik (vanuit deze map):  python3 -I maak.py
Daarna de PDF:  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \
    --print-to-pdf=Neryx-Roadmap-WBSO-2027.pdf --no-pdf-header-footer roadmap-wbso-2027.html

De opmaak komt uit de huisstijl (dzt-style.css en het logo zijn een kopie uit de repo dzt-style, commit 823ea10).
De inhoud staat alleen in inhoud.json; pas die aan en draai dit script opnieuw.
"""
import html, json, pathlib

M = pathlib.Path(__file__).parent
d = json.loads((M / "inhoud.json").read_text(encoding="utf-8"))
e = html.escape


def blok(b):
    if "tekst" in b:
        return f"<p>{e(b['tekst'])}</p>"
    if "subkop" in b:
        return f"<h3>{e(b['subkop'])}</h3>"
    if "lijst" in b:
        return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in b["lijst"]) + "</ul>"
    if "tabel" in b:
        t = b["tabel"]
        kop = "".join(f"<th>{e(k)}</th>" for k in t["kolommen"])
        rijen = "".join("<tr>" + "".join(f"<td>{e(str(c))}</td>" for c in r) + "</tr>" for r in t["rijen"])
        return f'<table class="dz-table"><thead><tr>{kop}</tr></thead><tbody>{rijen}</tbody></table>'
    raise ValueError(b)


kpis = "".join(
    f'<div class="dz-kpi{" dz-accent" if i == 0 else ""}"><div class="dz-kpi-label">{e(c["label"])}</div>'
    f'<div class="dz-kpi-num">{e(c["waarde"])}</div><div class="dz-kpi-delta">{e(c.get("toelichting", ""))}</div></div>'
    for i, c in enumerate(d["cijfers"]))
def groepen(blokken):
    """Een tussenkop en wat eronder hoort blijven op één pagina bij elkaar."""
    uit, groep = [], []
    for b in blokken:
        if "subkop" in b and groep:
            uit.append(groep)
            groep = []
        groep.append(b)
    if groep:
        uit.append(groep)
    return "".join('<div class="groep">' + "".join(blok(b) for b in g) + "</div>" for g in uit)


def klassen(s):
    k = "dz-section"
    if s.get("nieuwe_pagina"):
        k += " nieuw"
    if s.get("bijeen"):
        k += " bijeen"
    return k


secties = "".join(
    f'<section class="{klassen(s)}"><h2>{e(s["kop"])}</h2>' + groepen(s["blokken"]) + "</section>"
    for s in d["secties"])

pagina = f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<title>{e(d['titel'])} · DZ Technologies</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="dzt-style.css">
<style>
  /* vier gelijke tegels, ook als de inhoud breed is */
  .dz-grid-4 {{ grid-template-columns: repeat(4, minmax(0, 1fr)) !important; gap: 12px !important; }}
  /* logo links, soort stuk rechts, ook op een smal blad (de huisstijl zet ze daar onder elkaar) */
  .dz-letterhead {{ display: flex !important; flex-direction: row !important; justify-content: space-between !important; align-items: center !important; text-align: left; }}
  .dz-letterhead .dz-right {{ text-align: right; }}
  .dz-kpi {{ min-width: 0; overflow: hidden; }}
  .dz-kpi {{ padding: 14px 14px; }}
  .dz-kpi .dz-kpi-label {{ font-size: .58rem; letter-spacing: .08em; min-height: 2.4em; }}
  .dz-kpi .dz-kpi-num {{ font-size: 1.25rem; font-weight: 500; white-space: nowrap; margin-top: 4px; }}
  .dz-kpi .dz-kpi-delta {{ font-size: .62rem; font-weight: 400; margin-top: 4px; color: var(--dz-mid); overflow-wrap: anywhere; }}
  .dz-grid-4 {{ margin-bottom: 14px; }}
  /* bij elkaar houden: een tussenkop met zijn tekst, en een korte sectie met zijn tabel */
  .groep, .dz-section.bijeen {{ break-inside: avoid; page-break-inside: avoid; }}
  /* koppen: lucht onder de titel en boven en onder een tussenkop */
  .dz h2 {{ margin: 0 0 14px; }}
  .dz h3 {{ font-size: 1.05rem; margin: 16px 0 6px; }}
  .dz p {{ margin: 0 0 10px; }}
  .dz ul {{ margin: 0 0 10px 18px; padding: 0; }}
  .dz li {{ margin: 0 0 5px; }}
  /* tabellen: dezelfde lettergrootte als de tekst */
  .dz-table, .dz-table td {{ font-size: inherit; }}
  .dz-table th {{ font-size: .92em; }}
  .dz-table td, .dz-table th {{ vertical-align: top; padding: 8px 12px; }}
  .dz-table {{ break-inside: auto !important; margin: 12px 0; }}
  .dz-table tr {{ break-inside: avoid; }}
  @media print {{
    /* de browser zet anders zelf een kop- en voettekst met het adres van de pagina */
    @page {{ size: A4; margin: 16mm 15mm; @top-left {{ content: ""; }} @top-right {{ content: ""; }} @bottom-left {{ content: ""; }} @bottom-right {{ content: ""; }} }}
    /* geen witruimte of lijn onder een sectie: die schoof door naar een lege pagina */
    .dz-section {{ padding: 16px 0 0; }}
    .dz-section.nieuw {{ break-before: page; padding-top: 0; border-top: none; }}
    .dz-footer {{ margin-top: 24px; }}
  }}
</style>
</head>
<body class="dz">
<div class="dz-wrap">
  <header class="dz-letterhead">
    <div class="dz-brand"><img src="logo-icon.png" alt="" width="36" height="36"> DZ Technologies</div>
    <div class="dz-right">Technology Roadmap · {e(d['versie'])} · {e(d['datum'])}</div>
  </header>
  <section class="dz-cover">
    <p class="dz-kicker">{e(d['soort'])}</p>
    <h1>{e(d['titel'])}</h1>
    <p class="dz-lead">{e(d['lead'])}</p>
    <p class="dz-muted">{e(d['meta'])}</p>
  </section>
  <section class="dz-section"><div class="dz-grid dz-grid-4">{kpis}</div></section>
  {secties}
  <footer class="dz-footer">{e(d['voettekst'])}</footer>
</div>
</body>
</html>
"""
(M / "roadmap-wbso-2027.html").write_text(pagina, encoding="utf-8")
print("geschreven:", M / "roadmap-wbso-2027.html")

# dezelfde pagina als één bestand: de stijl en het logo erin, zodat hij overal te openen is
import base64
css = (M / "dzt-style.css").read_text(encoding="utf-8")
logo = base64.b64encode((M / "logo-icon.png").read_bytes()).decode()
los = pagina.replace('<link rel="stylesheet" href="dzt-style.css">', "<style>" + css + "</style>")
los = los.replace('src="logo-icon.png"', 'src="data:image/png;base64,' + logo + '"')
(M / "Neryx-Roadmap-WBSO-2027-zelfstandig.html").write_text(los, encoding="utf-8")
print("geschreven:", M / "Neryx-Roadmap-WBSO-2027-zelfstandig.html")
