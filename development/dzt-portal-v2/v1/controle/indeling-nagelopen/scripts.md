# Indeling nagelopen: de scripts in `scripts/`

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). **Nagelopen door:** Claude, 21 december 2026, op verzoek van Losseny (*"loop de 157 meldingen over de indeling na"*). Overzicht: [indeling-nagelopen.md](indeling-nagelopen.md).

**Soort A, 44 meldingen.** De map `scripts/` staat in de indeling als geheel bij `uitrol-en-bewaking`. De schrijvers meldden dat de meeste scripts de beheeropdracht van één module zijn. Dezelfde scripts zijn vaak twee keer gemeld: door de module zelf en door `uitrol-en-bewaking`.

**Besloten en doorgevoerd** (besluit Losseny, 21 december 2026: *"verdeel scripts per bestand en voer de 11 verplaatsingen door"*; zie [doorgevoerd.md](doorgevoerd.md)). Het voorstel van Claude van 21 december 2026 was: `scripts/` per bestand verdelen in `scripts/indeling.py`, zoals al gebeurt bij `werk/`, `mail/` en `kantoor/`. De tabel hieronder is de voorgestelde toewijzing. Wat niet in de tabel staat, blijft bij `uitrol-en-bewaking`.

**Hoe nagelopen:** de naam van het script, wat de schrijver van de module erover meldde (die las het script) en de kolom "Gebruikt zelf": de modules waarvan het script bestanden importeert, bepaald met `scripts/gebruik.py`. Die kolom is een aanwijzing en geen bewijs: veel scripts importeren alleen `db.mjs` en een gedeelde hulp. De scripts zelf zijn door Claude niet gelezen.

| Script | Voorgestelde module | Gebruikt zelf (aantal bestanden per module) | Opmerking |
|---|---|---|---|
| `scripts/codex.mjs` | `samenwerking` | samenwerking (1), server (1) | beschreven als SAM-05, 06, 09, 10 en 11 |
| `scripts/concept-meting.mjs` | `mail-weging-en-concepten` | server (1) | de melder schreef alleen "Mail"; de module is afgeleid van de naam `[onbekend]` |
| `scripts/deel.mjs` | `gedeeld-uit-whatsapp` | server (1), werknemers-en-locatie (1) | beschreven als DEL-11 |
| `scripts/droogloop-offertewijziging.mjs` | `mail-naar-werk` | server (1), mail-weging-en-concepten (1), mail-naar-werk (1) | volgt `mail/offertewijziging.mjs`; de melder schreef "offertes" |
| `scripts/eigenaar-slot.mjs` | `identiteit` | server (1), identiteit (1) | beschreven als IDT-40 |
| `scripts/fit.mjs` | `prive` | server (2) |  |
| `scripts/groei.mjs` | `prive` | prive (4), vandaag-en-dag (1), server (1) |  |
| `scripts/harvest-afkoppelen.mjs` | `harvest-en-overstap` | server (1), geheimen-en-koppelingen (1), harvest-en-overstap (1) | beschreven als HAR-15 |
| `scripts/harvest-betaald.mjs` | `facturen` | server (2), facturen (1) |  |
| `scripts/hr-plusmin.mjs` | `hr-en-offboarding` | geen | beschreven als HRO-12 |
| `scripts/hr-vul.mjs` | `hr-en-offboarding` | geen | beschreven als HRO-12 |
| `scripts/idee.mjs` | `verslag-en-opnames` | verslag-en-opnames (3), geheimen-en-koppelingen (2), server (1), werknemers-en-locatie (1) | beschreven als VSL-25 |
| `scripts/inkoop.mjs` | `inkoop` | server (1), inkoop (1) |  |
| `scripts/intake-droogloop.mjs` | `service` | server (3), service (2), geheimen-en-koppelingen (1), klanten (1) |  |
| `scripts/kantoor-bericht.mjs` | `kantoor-motor` | server (1), kantoor-motor (1) |  |
| `scripts/kantoor-leads.mjs` | `kantoor-motor` | server (1), kantoor-motor (1) |  |
| `scripts/kantoor.mjs` | `kantoor-motor` | server (2), kantoor-motor (1) |  |
| `scripts/ketens.mjs` | `regels-en-ketens` | regels-en-ketens (3), server (1), geheimen-en-koppelingen (1) | beschreven als RGL-34 |
| `scripts/klantmail.mjs` | `klantportaal` | klantportaal (2), server (1), geheimen-en-koppelingen (1) | beschreven in KPO-45 |
| `scripts/learning.mjs` | `learning` | learning (4), server (1) | beschreven als LRN-39 |
| `scripts/licentie-import.mjs` | `project-uitvoering` | server (2) | beschreven als PUI-52 |
| `scripts/locatie.mjs` | `werknemers-en-locatie` | server (1), werknemers-en-locatie (1) |  |
| `scripts/mail-tekstherstel.mjs` | `mail-kern` | mail-kern (3), server (2), vandaag-en-dag (1), geheimen-en-koppelingen (1) |  |
| `scripts/mail.mjs` | `mail-kern` | mail-kern (2), server (1), geheimen-en-koppelingen (1), mail-weging-en-concepten (1), achtergrond-en-ai (1) |  |
| `scripts/marketing.mjs` | `marketing-en-content` | server (1), geheimen-en-koppelingen (1), mail-naar-werk (1), marketing-en-content (1) | beschreven in MKT-18 |
| `scripts/meldingen.mjs` | `vandaag-en-dag` | server (1), geheimen-en-koppelingen (1) | de map `meldingen/` staat bij deze module |
| `scripts/neryx-box.mjs` | `project-documenten` | server (1), werknemers-en-locatie (1) | beschreven als PDO-46 |
| `scripts/offerte-versie-samenvoegen.mjs` | `offertes` | server (2) |  |
| `scripts/oplevering.mjs` | `project-uitvoering` | server (1) | beschreven als PUI-11 |
| `scripts/opvolgen.mjs` | `kansen` | server (1), geheimen-en-koppelingen (1) |  |
| `scripts/rinkel.mjs` | `rinkel` | server (1), werknemers-en-locatie (1) | beschreven als RNK-07 tot en met RNK-09 |
| `scripts/sales-import.mjs` | `kansen` | kansen (2), server (1), geheimen-en-koppelingen (1), mail-naar-werk (1) |  |
| `scripts/salesapp.mjs` | `kansen` | server (1) |  |
| `scripts/sleutel-mcp.mjs` | `geheimen-en-koppelingen` | geheimen-en-koppelingen (1) | de melder noemt ook de MCP op afstand |
| `scripts/stemnotitie.mjs` | `verslag-en-opnames` | server (1), werknemers-en-locatie (1) | beschreven als VSL-20 |
| `scripts/strategie.mjs` | `prive` | server (1), prive (1) |  |
| `scripts/triage.mjs` | `service` | service (2), server (1), geheimen-en-koppelingen (1) |  |
| `scripts/uren.mjs` | `uren` | server (1) | al beschreven als URN-46 en HOM-36 |
| `scripts/verbouwing.mjs` | `prive` | server (1) |  |
| `scripts/vraag.mjs` | `assistent-en-gesprek` | server (1) | of `kantoor-motor`, afhankelijk van het besluit over `kantoor/vraag.mjs` in [hele-bestanden.md](hele-bestanden.md) |
| `scripts/webaanvraag.mjs` | `kansen` | server (1), geheimen-en-koppelingen (1), kansen (1) |  |
| `scripts/werk.mjs` | `service` | service (3), server (2), geheimen-en-koppelingen (1), mail-naar-werk (1), projecten (1) |  |
| `scripts/werknemers.mjs` | `werknemers-en-locatie` | server (1), werknemers-en-locatie (1) |  |

## Blijft bij `uitrol-en-bewaking`

Niet gemeld als verkeerd ingedeeld:

- `scripts/ai-meting.mjs` (gebruikt zelf: geen)
- `scripts/opruimen.mjs` (gebruikt zelf: geen)
- `scripts/proef.mjs` (gebruikt zelf: vandaag-en-dag (2), server (2), prive (2), learning (2), care (1), geheimen-en-koppelingen (1), werknemers-en-locatie (1), achtergrond-en-ai (1), toetsen-en-poorten (1))
- `scripts/taak-uren.ps1` (gebruikt zelf: geen)

## De meldingen, letterlijk

### Gemeld door `gedeeld-uit-whatsapp`

- scripts/deel.mjs: staat volgens indeling.md bij uitrol-en-bewaking (scripts/), maar beheert alleen de toestelsleutels van deze module; hier beschreven als DEL-11

### Gemeld door `harvest-en-overstap`

- scripts/harvest-afkoppelen.mjs: staat door de map scripts/ bij uitrol-en-bewaking, maar het is de laatste import plus het afkoppelen van Harvest; hoort bij harvest-en-overstap (hier beschreven als HAR-15)
- scripts/harvest-betaald.mjs: staat door scripts/ bij uitrol-en-bewaking; het zet een Harvest-factuur in het portaal op betaald via facturen.mjs en hoort bij facturen

### Gemeld door `home`

- scripts/uren.mjs:42-51 (de opdracht home voor de persoonlijke Home) staat bij uitrol-en-bewaking; hier kort beschreven als HOM-36

### Gemeld door `hr-en-offboarding`

- scripts/hr-vul.mjs en scripts/hr-plusmin.mjs: via scripts/ ingedeeld bij uitrol-en-bewaking, maar ze gaan alleen over HR; beschreven als HRO-12 in hr-en-offboarding.

### Gemeld door `identiteit`

- scripts/eigenaar-slot.mjs: ingedeeld bij uitrol-en-bewaking, maar is het enige middel om de stand van het tweede slot te zetten; hier beschreven als IDT-40

### Gemeld door `kansen`

- scripts/salesapp.mjs, scripts/opvolgen.mjs, scripts/webaanvraag.mjs en scripts/sales-import.mjs vallen volgens indeling.md onder uitrol-en-bewaking (map scripts/), maar ze dienen alleen deze module. Ze staan hier als KNS-12, KNS-25 en KNS-38 met de opmerking '(deel)'.

### Gemeld door `klantportaal`

- scripts/klantmail.mjs (nu uitrol-en-bewaking via scripts/) dient alleen de klantmail en hoort bij klantportaal; beschreven in KPO-45

### Gemeld door `learning`

- scripts/learning.mjs: staat volgens de indeling bij uitrol-en-bewaking (scripts/), maar is alleen de beheeropdrachtregel van Learning (profiel, keurder, stage, batch, video's, vragen, push). Het is de enige manier om een profiel te maken. Kort beschreven als LRN-39

### Gemeld door `mail-kern`

- scripts/mail.mjs (beheer van DZT Mail: vlaggen, sleutel, verzonden, handtekening, push): niet in de bronnen van een mailmodule maar hoort volgens mij bij mail-kern

### Gemeld door `marketing-en-content`

- scripts/marketing.mjs: staat in indeling.md bij uitrol-en-bewaking (map scripts/), maar start alleen de import uit Notion van marketing/import.mjs; hoort bij marketing-en-content (hier beschreven in MKT-18)

### Gemeld door `prive`

- scripts/fit.mjs, scripts/groei.mjs, scripts/verbouwing.mjs en scripts/strategie.mjs (module Uitrol en bewaking) horen inhoudelijk bij Privé; ze zijn hier beschreven als PRV-02 en PRV-43

### Gemeld door `project-documenten`

- scripts/neryx-box.mjs: valt volgens de indeling onder uitrol-en-bewaking (scripts/), maar beheert de Neryx-boxen en de vlaggen neryx.doc en neryx.doc.schrijven; hoort bij project-documenten (beschreven als PDO-46)

### Gemeld door `project-uitvoering`

- scripts/oplevering.mjs (de schakelaar per project) staat via scripts/ bij uitrol-en-bewaking, maar hoort functioneel bij project-uitvoering (beschreven als PUI-11)
- scripts/licentie-import.mjs staat via scripts/ bij uitrol-en-bewaking, maar hoort functioneel bij project-uitvoering (beschreven als PUI-52)

### Gemeld door `regels-en-ketens`

- scripts/ketens.mjs: staat in scripts/ (indeling: uitrol-en-bewaking) maar zet alleen de flags van deze module en draait droogloop en schaduw van de keten-rondes; hoort bij regels-en-ketens (beschreven als RGL-34)

### Gemeld door `rinkel`

- scripts/rinkel.mjs: volgens indeling.md bij uitrol-en-bewaking (via scripts/), maar beheert alleen rinkel_sleutel en leest rinkel_gesprek; hoort bij rinkel. Is hier beschreven als RNK-07 tot en met RNK-09 en in koppelingen.md genoemd

### Gemeld door `samenwerking`

- scripts/codex.mjs staat bij uitrol-en-bewaking, maar voert alle stappen van de publicatieroute van `codex/` uit (aanvraag, review, publiceer, terug, schakelaar); het hoort inhoudelijk bij samenwerking en is hier als SAM-05, 06, 09, 10 en 11 beschreven met de naam van de andere module erbij

### Gemeld door `uitrol-en-bewaking`

- scripts/uren.mjs: hoort bij de module uren (daar al beschreven als URN-46)
- scripts/kantoor.mjs, scripts/kantoor-bericht.mjs, scripts/kantoor-leads.mjs, scripts/vraag.mjs: Kantoor en Vraag DZT
- scripts/mail.mjs, scripts/mail-tekstherstel.mjs, scripts/concept-meting.mjs: Mail
- scripts/werk.mjs, scripts/intake-droogloop.mjs, scripts/triage.mjs: Werk en Service
- scripts/opvolgen.mjs, scripts/sales-import.mjs, scripts/salesapp.mjs, scripts/webaanvraag.mjs: Sales
- scripts/droogloop-offertewijziging.mjs, scripts/offerte-versie-samenvoegen.mjs: offertes
- scripts/harvest-afkoppelen.mjs, scripts/harvest-betaald.mjs: harvest-en-overstap en facturen
- scripts/fit.mjs, scripts/groei.mjs, scripts/verbouwing.mjs: prive
- scripts/hr-plusmin.mjs, scripts/hr-vul.mjs: HR
- scripts/strategie.mjs: Strategie
- scripts/learning.mjs: Learning
- scripts/licentie-import.mjs, scripts/oplevering.mjs: project-uitvoering
- scripts/inkoop.mjs: inkoop
- scripts/deel.mjs: gedeeld-uit-whatsapp
- scripts/locatie.mjs: locatie
- scripts/marketing.mjs: Marketing
- scripts/ketens.mjs: ketens
- scripts/klantmail.mjs: klantportaal
- scripts/codex.mjs: samenwerking (de publicatieroute voor Codex)
- scripts/eigenaar-slot.mjs: identiteit (het tweede slot van de eigenaar)
- scripts/sleutel-mcp.mjs: geheimen-en-koppelingen of de MCP op afstand
- scripts/werknemers.mjs, scripts/meldingen.mjs, scripts/idee.mjs, scripts/rinkel.mjs, scripts/stemnotitie.mjs, scripts/neryx-box.mjs: de module van het gelijknamige onderdeel (AI-werknemers, meldingen, idee, rinkel, stemnotities, neryx)

### Gemeld door `verslag-en-opnames`

- scripts/idee.mjs: ingedeeld bij uitrol-en-bewaking (via scripts/), maar dient alleen de idee-recorder (sleutels, stand, opnieuw, proef); hoort bij verslag-en-opnames. Hier toch beschreven als VSL-25 met die kanttekening.
- scripts/stemnotitie.mjs: ingedeeld bij uitrol-en-bewaking (via scripts/), maar dient alleen de stemnotities (laptopsleutels en stand); hoort bij verslag-en-opnames. Hier toch beschreven als VSL-20 met die kanttekening.

### Gemeld door `werknemers-en-locatie`

- scripts/werknemers.mjs: staat in scripts/ (uitrol-en-bewaking), maar is de enige beheerweg van deze module; hoort bij werknemers-en-locatie
- scripts/locatie.mjs: idem, hoort bij werknemers-en-locatie
