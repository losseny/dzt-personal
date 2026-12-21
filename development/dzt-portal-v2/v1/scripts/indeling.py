#!/usr/bin/env python3
"""De indeling van de repo van het portaal (v1) in modules, als één bron.

Gebruik (vanuit de hoofdmap van dzt-personal):

    python3 -I development/dzt-portal-v2/v1/scripts/indeling.py <pad naar dzt-portal op het meetpunt>

Schrijft aanpak/indeling.md, modules/modules.md en per domein modules/<domein>/<domein>.md. Controleert dat elke map en elk
bestand van de repo bij precies één module hoort en meldt wat niet of dubbel is toegewezen. Met --json als tweede argument
drukt het alleen de lijst van modules af (voor het verdelen van het werk).

De toewijzing zelf staat hieronder in DOMEINEN. Een wijziging in de indeling is een wijziging in dit bestand.
"""
import json
import os
import subprocess
import sys

REPO = os.path.abspath(os.path.expanduser(sys.argv[1]))
BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REST = "rest"


def m(naam, code, wat, mappen=(), bestanden=(), delen=None, let_op=""):
    return dict(naam=naam, code=code, wat=wat, mappen=list(mappen), bestanden=list(bestanden), delen=delen or {}, let_op=let_op)


GEDEELD = [  # uit controle/indeling-nagelopen/gedeelde-hulp.md (21 december 2026)
    ("`geld.mjs`", "facturen", "facturen (2), prive (2), offertes (2), declaraties, harvest-en-overstap, payroll, vandaag-en-dag"),
    ("`factuur_pdf.mjs` (de PDF-motor)", "facturen", "project-uitvoering (3), projecten (3), klantportaal (2), learning (2), verslag-en-opnames (2) en meer"),
    ("`gmail.mjs`", "mail-kern", "facturen, project-uitvoering, mail-weging-en-concepten, offertes, uitrol-en-bewaking, server, service (elk 1)"),
    ("`kantoor/leveranciers.mjs`", "kantoor-motor", "orders-en-po (3), kantoor-hulp (2), schil, klanten, mail-kern, project-uitvoering, offertes, server"),
    ("`kantoor/linear.mjs`", "kantoor-motor", "service (2), vandaag-en-dag (2), kantoor-motor, mail-naar-werk, projecten"),
    ("`klantportaal/smtp.mjs`", "klantportaal", "uitrol-en-bewaking (2), server, service; geen bestand van klantportaal buiten de toets"),
    ("`klantportaal/webauthn.mjs`", "klantportaal", "identiteit (1), klantportaal (1)"),
    ("`mail/planblok.mjs` (feestdag, `VRIJ`, `SPORT`, `WERKDAG`)", "mail-naar-werk", "vandaag-en-dag (3), hr-en-offboarding (2), mail-kern (2), bank-en-amex, beveiliging, profiel-en-team, werknemers-en-locatie en meer"),
    ("`mail/stil.mjs` (`werkdagenTussen`)", "mail-weging-en-concepten", "hr-en-offboarding (2), klanten, mail-kern, orders-en-po, server"),
    ("`mail/weging.mjs` (`vraagClaudeCli`, de AI-aanroep)", "mail-weging-en-concepten", "vandaag-en-dag (4), mail-weging-en-concepten (4), mail-naar-werk (3), prive (2) en meer"),
    ("`learning/stof.mjs` (`inLearning`)", "learning", "learning (4), kantoor-hulp (2), hr-en-offboarding, kantoor-motor, samenwerking, uitrol-en-bewaking, server"),
    ("`po/pdftekst.py`", "orders-en-po", "inkoop, project-uitvoering, orders-en-po (elk 1)"),
]

DOMEINEN = [
    ("platform", "Platform", [
        m("server", "SRV", "de server, de hosts, statische bestanden en de router",
          bestanden=["server.mjs", "hulp.mjs", "db.mjs", "adresteller.mjs", "package.json", "package-lock.json", ".nvmrc", ".gitignore"],
          let_op="`server.mjs` start bijna alle achtergrondtaken en bevat routes van andere modules; beschrijf hier de server zelf en wat bij geen andere module hoort."),
        m("identiteit", "IDT", "inloggen, rollen, rechten en het tweede slot van de eigenaar",
          mappen=["eigenaarslot"], bestanden=["access.mjs", "google-login.mjs", "login.html", "opslot.js"],
          delen={"scripts": ["eigenaar-slot.mjs"]},
          let_op="De sloten per host en per rol staan in `server.mjs`."),
        m("achtergrond-en-ai", "ACH", "het raamwerk voor achtergrondtaken, de AI-route, het privacyfilter en push",
          bestanden=["achtergrond.mjs", "ai-route.mjs", "privacyfilter.mjs", "push.mjs"]),
        m("geheimen-en-koppelingen", "GEH", "de geheimenstore, de sleutelscripts, de Notion-koppeling en Drive",
          bestanden=["geheimen.mjs", "koppeling.mjs", "drive.mjs", "sleutel-backup.mjs", "sleutel-drive-amex.mjs", "sleutel-drive-docmap.mjs",
                     "sleutel-drive-lezen.mjs", "sleutel-drive.mjs", "sleutel-harvest.mjs", "sleutel-notion-schrijven.mjs", "sleutel-notion.mjs",
                     "sleutel-openai.mjs", "sleutel-routes.mjs"], delen={"scripts": ["sleutel-mcp.mjs"]},
          let_op="Alleen de naam van de plek van een geheim, nooit een waarde."),
        m("uitrol-en-bewaking", "UIT", "starten, uitrollen, terugrollen, back-up, de wachter en de voordeur",
          mappen=["voordeur", ".github"], delen={"scripts": REST},
          bestanden=["herstart.mjs", "uitrol.mjs", "uitrol-toets.mjs", "wachter.mjs", "wachter-toets.mjs", "setup.mjs", "backup.mjs",
                     "herstelproef.mjs", "productieslot.mjs", "productieslot-toets.mjs"]),
        m("toetsen-en-poorten", "TPO", "de toetsketen, de toetsdatabase, de bouwpoort en de SQL-poort",
          bestanden=["toets.mjs", "toets-keten.mjs", "toets-slot.mjs", "toetsdb.mjs", "bouwpoort.mjs", "bouwpoort.json", "sql-poort.mjs", "sql-poort.json"],
          let_op="`toets.mjs` is de hoofdtoets van veel modules; beschrijf hier de opzet, niet elke toets."),
        m("datamodel", "DAT", "het mechanisme van de migraties en het datamodel als geheel, per groep tabellen",
          mappen=["migraties"],
          let_op="469 migraties: lees het mechanisme en een steekproef en bouw de groepen op uit inventaris/tabellen. Een functionaliteit is hier een groep tabellen met zijn regels (sloten, triggers, rechten op de database)."),
        m("beveiliging", "BEV", "de securitybot", mappen=["beveiliging"]),
        m("samenwerking", "SAM", "de werkregels voor Claude en Codex, releases en de bestaande documentatie van v1",
          mappen=["codex", "releases", "docs"], bestanden=["CLAUDE.md", "AGENTS.md"], delen={"scripts": ["codex.mjs"]},
          let_op="Van `docs/` en `CLAUDE.md` een overzicht: welk document of welke sectie waarover gaat en bij welke module het hoort. De inhoud van Strategie niet overnemen."),
    ]),
    ("schil-en-home", "Schil en Home", [
        m("schil", "SCH", "de gedeelde schil: menu, thema, offline-hulp, de stijl en documenten in de huisstijl",
          mappen=["iconen", "huisstijl"], bestanden=["dzt-schil.js", "schilwerker.js", "dzt-app.css"]),
        m("home", "HOM", "Home in het portaal, het dashboard per sectie, Volgende en kies je dashboard",
          mappen=["portaal", "sectie", "volgende", "kies"],
          delen={"kantoor": ["dashboardkeuze.mjs", "toets-dashboardkeuze.mjs"]}),
        m("zoeken-en-inbox", "ZOE", "zoeken door alle modules, de inbox en de eigen todo's", mappen=["zoek", "inbox", "eigentodo"]),
        m("profiel-en-team", "PRF", "profiel, Team, Je dag, Wie is waar, het kantoorscherm en punten en seizoen",
          mappen=["profiel", "team", "wieiswaar", "kantoorscherm", "seizoen"]),
    ]),
    ("uren-en-reizen", "Uren en reizen", [
        m("uren", "URN", "uren schrijven, weken, indienen en goedkeuren, de Uren-app",
          mappen=["urenapp"], bestanden=["uren.mjs", "urenimport.mjs", "toets-uren-reis-agenda.mjs"], delen={"scripts": ["uren.mjs"]}, let_op="De proefmodule; al geschreven."),
        m("uren-mcp", "MCP", "de team-MCP: de koppeling van Claude voor het team, met zijn groepen tools", mappen=["urenmcp"]),
        m("ritten-en-reiskosten", "RIT", "ritten, het vertrekadres, de routeberekening en reiskosten",
          mappen=["ritten"], bestanden=["ritten.mjs", "ritnalopen.mjs", "vertrekadres.mjs", "reiskosten.mjs", "reiskosten-toets.mjs"]),
        m("declaraties", "DEC", "declaraties en bonnen", mappen=["declaraties"], bestanden=["declaraties.mjs"]),
        m("verlof", "VRL", "verlof, vrije uren en overwerk", mappen=["verlof"]),
        m("payroll", "PAY", "uren naar payroll", mappen=["payroll"]),
        m("harvest-en-overstap", "HAR", "de import uit Harvest en de overstap", bestanden=["harvest.mjs", "overstap.mjs"], delen={"scripts": ["harvest-afkoppelen.mjs"]}),
    ]),
    ("werk", "Werk (Service, Projecten, Dev)", [
        m("service", "SVC", "tickets en support: Mijn werk, storingen, escalatie, troubleshoot, taaktemplates en de triage",
          mappen=["klus", "triage"], delen={"werk": REST, "scripts": ["werk.mjs", "intake-droogloop.mjs", "triage.mjs"]},
          let_op="Het scherm staat in `werk/scherm.js`; beschrijf daaruit het deel van Service en het Dev-bord."),
        m("projecten", "PRJ", "projecten, projecttaken, uitvoering uit de agenda, projectlog, projectnotities en overleg",
          delen={"werk": ["projecten.mjs", "projecttaken.mjs", "projectauto.mjs", "projectlog.mjs", "projectnotitie.mjs",
                          "meetingrapport.mjs", "toets-nieuwproject.mjs", "toets-projectauto.mjs", "dubbel.mjs", "partner.mjs",
                          "toets-partner.mjs", "toets-klantoverzicht.mjs"]},
          let_op="Het scherm staat in `werk/scherm.js`; beschrijf daaruit het deel van Projecten."),
        m("werk-scherm", "WSC", "de pagina van Werk als geheel: opbouw, navigatie, offline en de servicewerker",
          delen={"werk": ["scherm.js", "offline.js", "sw.js", "werk.html", "toets-offline.mjs", "werk.webmanifest"]},
          let_op="De functionaliteiten van Service en Projecten horen bij die modules; beschrijf hier het raamwerk van het scherm en wat overblijft."),
        m("project-documenten", "PDO", "documenten per project, projectdocumentatie, de documentatiemap in Drive en Neryx-documentatie",
          mappen=["documenten", "docmap", "neryx"],
          delen={"werk": ["projectdoc.mjs", "projectdoc-import.mjs", "projectdoc-rapport.mjs", "toets-projectdoc.mjs", "engineering.mjs"],
                 "scripts": ["neryx-box.mjs"]}),
        m("project-uitvoering", "PUI", "voortgang, scope en levering, oplevering, pakbonnen, Onderweg en Binnen en licenties",
          mappen=["voortgang", "scope", "oplevering", "pakbon", "ontvangst", "licentie"],
          delen={"scripts": ["licentie-import.mjs", "oplevering.mjs"]}),
        m("verslag-en-opnames", "VSL", "van meeting naar verslag, de Wispr-lezer, stemnotities en de idee-recorder",
          mappen=["verslag", "wispr", "stemnotitie", "idee"],
          delen={"scripts": ["idee.mjs", "stemnotitie.mjs"]}),
    ]),
    ("klanten", "Klanten", [
        m("klanten", "KLA", "klantprofielen, de klantkaart, klantdocumenten en een nieuwe klant", delen={"klanten": REST}),
        m("care", "CAR", "Care en het Care-rapport", mappen=["care"], bestanden=["care.mjs"]),
        m("klantportaal", "KPO", "Mijn DZT: het klantportaal, de klantlogin en de offerte als webpagina", mappen=["klantportaal", "webofferte"],
          delen={"scripts": ["klantmail.mjs"]}),
        m("rinkel", "RNK", "wie belt er", mappen=["rinkel"], delen={"scripts": ["rinkel.mjs"]}),
    ]),
    ("sales", "Sales", [
        m("kansen", "KNS", "Deals, kansen, Vandaag in Sales, opvolgen, acquisitie en aanvragen van de website",
          mappen=["salesapp", "salesdb", "opvolgen", "acquisitie", "webaanvraag"],
          delen={"scripts": ["opvolgen.mjs", "sales-import.mjs", "salesapp.mjs", "webaanvraag.mjs"]}),
        m("offertes", "OFF", "offertes maken, importeren, de PDF, producten, termijnen en voorwaarden",
          mappen=["sales", "offertekit", "voorwaarden"],
          bestanden=["sales.mjs", "offerte-hoofdstuk.mjs", "offerte-lang.mjs", "offerte-regels.mjs", "offerte-uit-mail.mjs", "offerte_lees.py",
                     "offerte_pdf.py", "offertestatus.js", "offertestatus-toets.mjs", "producten.mjs", "producten-notion.mjs", "termijnen.mjs",
                     "termijnen-toets.mjs", "rekenaar.js", "rekenaar-toets.mjs", "toets-offerte-uit-mail.mjs",
                     "toets-offerteimport.mjs", "foto_verklein.py"], delen={"scripts": ["offerte-versie-samenvoegen.mjs"]}),
        m("orders-en-po", "ORD", "het orderoverzicht, PO binnen en inkooporders", mappen=["orders", "po", "inkooporder"],
          delen={"klanten": ["inkoop.mjs"]}),
    ]),
    ("geld", "Geld", [
        m("facturen", "FAC", "facturen, de factuur-PDF en geld als eenheid", bestanden=["facturen.mjs", "factuur_pdf.mjs", "geld.mjs"], delen={"scripts": ["harvest-betaald.mjs"]}),
        m("bank-en-amex", "BNK", "de bankimport en AMEX per periode", mappen=["amex"], bestanden=["bank.mjs"]),
        m("inkoop", "INK", "inkoopfacturen uit de mail", mappen=["inkoop"], delen={"scripts": ["inkoop.mjs"]}),
        m("bedrijf", "BDR", "het bedrijfsoverzicht", mappen=["bedrijf"]),
    ]),
    ("mail-en-communicatie", "Mail en communicatie", [
        m("mail-kern", "MLK", "DZT Mail: mailboxen, gesprekken, de werklijst, de koppeling met Gmail, regels en het losse mailvenster",
          mappen=["mailclient"], bestanden=["gmail.mjs", "mailweergave.js", "werklijst-toets.mjs"], delen={"mail": REST, "scripts": ["mail.mjs", "mail-tekstherstel.mjs"]},
          let_op="`mail/toets.mjs` is de gedeelde toets van de drie mailmodules."),
        m("mail-weging-en-concepten", "MLW", "de weging van mail, acties, concepten, versturen en verwijderen op klik, wachten en samenvatten",
          bestanden=["handtekening.mjs", "voorstel-toets.mjs"],
          delen={"mail": ["weging.mjs", "acties.mjs", "concepten.mjs", "concepten-ai.mjs", "concept-opdracht.mjs", "stapel.mjs", "verstuur.mjs",
                          "verwijder.mjs", "naar-gmail.mjs", "wachten.mjs", "samenvatting.mjs", "stil.mjs", "adrescheck.mjs", "toets-adrescheck.mjs",
                          "cc-dagzin.js", "offertewijziging.mjs"], "scripts": ["concept-meting.mjs"]}),
        m("mail-naar-werk", "MLN", "van mail naar werk: de mailronde, koppelregels, projectlog en bijlagen, het planblok en todo's",
          delen={"mail": ["mailronde.mjs", "koppelregel.mjs", "koppelregel-toets.mjs", "projectbijlage.mjs", "projectlog-regel.mjs",
                          "projectvoorstel.mjs", "planblok.mjs", "notion-todo.mjs", "todo-db.mjs", "toets-todo-db.mjs", "toets-mailronde.mjs"],
          "scripts": ["droogloop-offertewijziging.mjs"]}),
        m("chat-en-teambord", "CHT", "de chat voor het team en het teambord", mappen=["chat", "teambord"]),
        m("gedeeld-uit-whatsapp", "DEL", "gedeeld uit WhatsApp", mappen=["deel"], delen={"scripts": ["deel.mjs"]}),
    ]),
    ("command-kantoor-en-assistent", "Command, Kantoor en assistent", [
        m("command", "CMD", "het Command-scherm van de eigenaar als geheel",
          bestanden=["index.html", "app.js", "sw.js", "manifest.json"],
          let_op="`app.js` bevat schermen van bijna elk domein; die horen bij hun module. Beschrijf hier de opbouw, de navigatie, offline en per scherm in één regel bij welke module het hoort."),
        m("kantoor-motor", "KTM", "het Kantoor: de motor, de bronnen, de routes, tips, leads en de vraag aan het Kantoor", delen={"kantoor": REST, "scripts": ["kantoor.mjs", "kantoor-bericht.mjs", "kantoor-leads.mjs"]}),
        m("kantoor-hulp", "KTH", "het dossier, feedback, kies je dashboard, offerte binnen en de prijsaanvraag",
          delen={"kantoor": ["dossier.mjs", "feedback.mjs", "feedback-claude.mjs", "feedback-werk.mjs", "offerte-binnen.mjs",
                             "prijsaanvraag.mjs", "toets-dossier.mjs", "toets-feedback.mjs", "toets-offerte.mjs",
                             "toets-prijsaanvraag.mjs"]}),
        m("vandaag-en-dag", "VND", "Open, Vandaag, de dag, bundels en meldingen en de agenda",
          mappen=["vandaag", "dag", "meldingen"], bestanden=["agenda.mjs", "voorbereiding.mjs", "klaargezet.mjs", "jedag.js"],
          delen={"scripts": ["meldingen.mjs"]}),
        m("assistent-en-gesprek", "ASS", "de briefing, het scherm-kanaal, de gesprekstools voor Claude en Vraag DZT",
          mappen=["assistent", "scherm", "vraagdzt"], bestanden=["mcp.mjs", "mcp-http.mjs", "mcp-tools.mjs"], delen={"kantoor": ["vraag.mjs", "dzt-voor-het-team.md"], "scripts": ["vraag.mjs"]}),
        m("notities", "NOT", "notities, de notitie met AI, het dossier uit notities en notities uit Notion",
          bestanden=["notities.mjs", "notitie-ai.mjs", "notitie-dossier.mjs", "notion-notities.mjs", "toets-notitiefoto.mjs"]),
        m("regels-en-ketens", "RGL", "DZT Regels en ketens en stappen", mappen=["regels", "ketens"], delen={"scripts": ["ketens.mjs"]}),
        m("werknemers-en-locatie", "WNL", "het bord van de AI-werknemers en aanwezigheid", mappen=["werknemers", "locatie"],
          delen={"scripts": ["locatie.mjs", "werknemers.mjs"]}),
        m("notion-archief", "NAR", "het Notion-archief in de database", mappen=["notion-archief"]),
    ]),
    ("team-en-leren", "Team en leren", [
        m("learning", "LRN", "DZT Learning, de kennisbank en de gedeelde leermotor",
          mappen=["learning", "leren"], bestanden=["learning.html", "learning.js"], delen={"scripts": ["learning.mjs"]}),
        m("hr-en-offboarding", "HRO", "HR en offboarding", mappen=["hr", "offboarding"], delen={"scripts": ["hr-plusmin.mjs", "hr-vul.mjs"]},
          let_op="Alleen wat het scherm kan en wie erbij mag; geen inhoud en geen namen."),
    ]),
    ("marketing", "Marketing", [
        m("marketing-en-content", "MKT", "de contentagenda en de Content Hub", mappen=["marketing", "content"], delen={"scripts": ["marketing.mjs"]}),
    ]),
    ("prive", "Alleen de eigenaar (privé)", [
        m("prive", "PRV", "Groei, Fit, Verbouwing, Financiën en Strategie",
          mappen=["groei", "fit", "verbouwing", "financien", "strategie"],
          delen={"scripts": ["fit.mjs", "groei.mjs", "verbouwing.mjs", "strategie.mjs"]},
          let_op="Alleen wat het scherm kan en wie erbij mag; niets van de inhoud (leerstof, doelen, bedragen, besluiten)."),
    ]),
]

MODULES = [dict(x, domein=d, domeintitel=t, map=f"modules/{d}/{x['naam']}") for d, t, ms in DOMEINEN for x in ms]

# ---------------------------------------------------------------- controle tegen de repo
bestanden = subprocess.run(["git", "-C", REPO, "ls-files"], check=True, capture_output=True, text=True).stdout.split("\n")
bestanden = [f for f in bestanden if f]
eigenaar = {f: [] for f in bestanden}
fouten = []
for x in MODULES:
    for d in x["mappen"]:
        hit = [f for f in bestanden if f.startswith(d + "/")]
        if not hit:
            fouten.append(f"{x['naam']}: map {d}/ bestaat niet")
        for f in hit:
            eigenaar[f].append(x["naam"])
    for f in x["bestanden"]:
        if f not in eigenaar:
            fouten.append(f"{x['naam']}: bestand {f} bestaat niet")
        else:
            eigenaar[f].append(x["naam"])
    for d, lijst in x["delen"].items():
        if lijst == REST:
            continue
        for b in lijst:
            f = f"{d}/{b}"
            if f not in eigenaar:
                fouten.append(f"{x['naam']}: bestand {f} bestaat niet")
            else:
                eigenaar[f].append(x["naam"])
for x in MODULES:
    for d, lijst in x["delen"].items():
        if lijst == REST:
            x["delen_rest"] = sorted(f for f in bestanden if f.startswith(d + "/") and not eigenaar[f])
            for f in x["delen_rest"]:
                eigenaar[f].append(x["naam"])
for f, wie in eigenaar.items():
    if len(wie) != 1:
        fouten.append(f"{f}: {'niet toegewezen' if not wie else 'dubbel: ' + ', '.join(wie)}")
codes = [x["code"] for x in MODULES]
fouten += [f"code {c} is dubbel" for c in set(codes) if codes.count(c) > 1]

if len(sys.argv) > 2 and sys.argv[2] == "--json":
    for x in MODULES:
        x["klaar"] = os.path.exists(os.path.join(BASIS, x["map"], x["naam"] + ".md"))
    print(json.dumps(MODULES, ensure_ascii=False))
    sys.exit(1 if fouten else 0)


def kode(lijst):
    return ", ".join(f"`{n}`" for n in lijst)


def schrijf(pad, tekst):
    pad = os.path.join(BASIS, pad)
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "w", encoding="utf-8") as h:
        h.write(tekst.rstrip() + "\n")


def verplaatst(pad):
    """Een functionaliteit die na een verplaatsing alleen nog een verwijzing is (besluit Losseny, 21 december 2026)."""
    with open(pad, encoding="utf-8") as h:
        t = h.read()
    return "**Verplaatst" in t and "- **Wat:**" not in t


def stand(x):
    hoofd = os.path.join(BASIS, x["map"], x["naam"] + ".md")
    if not os.path.exists(hoofd):
        return "niet gestart", 0
    n = sum(1 for r, ds, fs in os.walk(os.path.join(BASIS, x["map"], "functionaliteiten")) for f in fs
            if f.endswith(".md") and not verplaatst(os.path.join(r, f)))
    return "geschreven", n


# aanpak/indeling.md
uit = """# Indeling: van mappen en bestanden naar modules

> **Status:** besloten (Losseny, 20 december 2026: *"ja is goed"* op de indeling in domeinen; de splitsing van `mail/`, `kantoor/` en
> `werk/` over meer modules is daarna door Claude gemaakt op zijn regel dat megabestanden niet de bedoeling zijn). Gewijzigd op
> 21 december 2026 (besluit Losseny: *"verdeel scripts per bestand en voer de 11 verplaatsingen door"*): `scripts/` per bestand
> verdeeld en elf bestanden of groepen verplaatst. Opnieuw gewijzigd op 21 december 2026 (besluit Losseny: *"alles klopt"* op het
> advies van Claude): vijf twijfelgevallen verplaatst. De onderbouwing staat in `controle/indeling-nagelopen/`.

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Waarom dit bestand bestaat:** een functionaliteit loopt vaak over meer dan één map van de repo. Dit bestand verdeelt elke map en
elk bestand over precies één module, zodat niets twee keer en niets nul keer wordt beschreven.

**Hoe gemaakt:** met `scripts/indeling.py`; de toewijzing staat in dat script. De toewijzing is gedaan op de naam van de map, de kop
van het grootste bestand en het menu van het portaal (`dzt-schil.js:664`). Niet elk bestand is vooraf gelezen: wat bij het schrijven
van een module verkeerd blijkt te staan, wordt in het script verplaatst.

**Controle:** het script vergelijkt de toewijzing met alle bestanden van de repo op het meetpunt.
"""
uit += f"Uitkomst: {len(bestanden)} bestanden, {len(MODULES)} modules in {len(DOMEINEN)} domeinen, "
uit += ("alles precies één keer toegewezen.\n" if not fouten else f"**{len(fouten)} fouten**:\n\n" + "".join(f"- {f}\n" for f in fouten))
for d, t, ms in DOMEINEN:
    uit += f"\n## {t}\n\nMap: `modules/{d}/`\n\n| Module | Code | Wat | Mappen van de repo | Losse bestanden |\n|---|---|---|---|---|\n"
    for x in ms:
        mp = [n + "/" for n in x["mappen"]] + [n + "/ (deel)" for n in x["delen"]]
        uit += f"| `{x['naam']}` | {x['code']} | {x['wat']} | {kode(mp)} | {kode(x['bestanden'])} |\n"
uit += "\n## Verdeelde mappen\n\nDeze mappen van de repo zijn per bestand over modules verdeeld: `werk/`, `mail/` en `kantoor/` omdat ze te groot zijn voor één module, `scripts/` omdat bijna elk script de beheeropdracht van één module is (besluit Losseny, 21 december 2026) en `klanten/` om één bestand.\n"
for d in sorted({d for x in MODULES for d in x["delen"]}):
    uit += f"\n### `{d}/`\n\n| Module | Bestanden |\n|---|---|\n"
    for x in MODULES:
        if d in x["delen"]:
            lijst = x.get("delen_rest") if x["delen"][d] == REST else [f"{d}/{b}" for b in x["delen"][d]]
            uit += f"| `{x['naam']}` | {kode(n.split('/', 1)[1] for n in lijst)} |\n"
uit += """
## Gedeelde bestanden

- `server.mjs` bevat routes en achtergrondtaken van bijna elke module. Elke module beschrijft zijn eigen routes en taken daaruit;
  `platform/server` beschrijft de server zelf.
- `app.js` (het Command-scherm) en `werk/scherm.js` bevatten schermen van meer modules. Elke module beschrijft zijn eigen deel;
  `command` en `werk-scherm` beschrijven het geheel.
- `toets.mjs` en `mail/toets.mjs` zijn gedeelde toetsen.

Twaalf bestanden staan bij één module maar worden door veel modules gebruikt. Ze blijven staan waar ze staan; elke andere module
noemt ze als koppeling (besluit Losseny, 21 december 2026: *"alles klopt"* op het advies van Claude). Het gebruik komt uit
`scripts/gebruik.py`; de onderbouwing staat in [../controle/indeling-nagelopen/gedeelde-hulp.md](../controle/indeling-nagelopen/gedeelde-hulp.md).

| Bestand of functie | Staat bij | Gebruikt door |
|---|---|---|
"""
uit += "".join(f"| {b} | `{w}` | {g} |\n" for b, w, g in GEDEELD)
uit += "\nWat een schrijver per module moet weten, staat in [aandachtspunten-per-module.md](aandachtspunten-per-module.md).\n"
schrijf("aanpak/indeling.md", uit)

# aanpak/aandachtspunten-per-module.md
uit = """# Aandachtspunten per module

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Waarom dit bestand bestaat:** wat de schrijver van een module vooraf moet weten, los van de toewijzing in [indeling.md](indeling.md).
Tot 21 december 2026 stond dit als sectie in `indeling.md`; het staat nu apart omdat het een ander onderwerp is (besluit Losseny,
21 december 2026: *"ja"* op de vraag of deze sectie naar een eigen bestand moet).

**Hoe gemaakt:** met `scripts/indeling.py`, uit het veld `let_op` per module.

"""
uit += "".join(f"- `{x['naam']}`: {x['let_op']}\n" for x in MODULES if x["let_op"])
schrijf("aanpak/aandachtspunten-per-module.md", uit)

# modules/modules.md en de domeinbestanden
uit = "# Modules van v1\n\n**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).\n\n"
uit += "Een map per domein, daarin een map per module. De opbouw van een module staat in [../aanpak/sjabloon-module.md](../aanpak/sjabloon-module.md), de toewijzing van de repo in [../aanpak/indeling.md](../aanpak/indeling.md). Deze lijst is gemaakt met `scripts/indeling.py`.\n\n"
uit += "| Domein | Module | Code | Wat | Stand | Functionaliteiten |\n|---|---|---|---|---|---|\n"
totaal = 0
for d, t, ms in DOMEINEN:
    dom = f"# {t}\n\nDomein van [de modules van v1](../modules.md).\n\n| Module | Code | Wat | Stand | Functionaliteiten |\n|---|---|---|---|---|\n"
    for x in ms:
        x2 = next(y for y in MODULES if y["naam"] == x["naam"])
        s, n = stand(x2)
        totaal += n
        link = f"[{x['naam']}]({d}/{x['naam']}/{x['naam']}.md)" if s == "geschreven" else x["naam"]
        uit += f"| [{t}]({d}/{d}.md) | {link} | {x['code']} | {x['wat']} | {s} | {n or ''} |\n"
        link = f"[{x['naam']}]({x['naam']}/{x['naam']}.md)" if s == "geschreven" else x["naam"]
        dom += f"| {link} | {x['code']} | {x['wat']} | {s} | {n or ''} |\n"
    schrijf(f"modules/{d}/{d}.md", dom)
uit += f"\nFunctionaliteiten in geschreven modules: {totaal}.\n"
schrijf("modules/modules.md", uit)

print(f"{len(bestanden)} bestanden, {len(MODULES)} modules, {len(DOMEINEN)} domeinen, {totaal} functionaliteiten geschreven, {len(fouten)} fouten")
for f in fouten[:40]:
    print("  " + f)
sys.exit(1 if fouten else 0)
