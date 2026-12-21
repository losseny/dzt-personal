# Indeling nagelopen: doorgevoerd op 21 december 2026

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Overzicht: [indeling-nagelopen.md](indeling-nagelopen.md).

**Besluit Losseny, 21 december 2026:** *"verdeel scripts per bestand en voer de 11 verplaatsingen door"*. Dat zijn vraag 1 en 2 uit het overzicht.

**Wat is gedaan (Claude, 21 december 2026):** in `scripts/indeling.py` zijn 55 bestanden verplaatst: 43 scripts uit `scripts/` en 12 andere bestanden (de 11 verplaatsingen; `werk/partner.mjs` ging samen met zijn toets). `aanpak/indeling.md` is opnieuw gemaakt en de controle vindt elk bestand van de repo bij precies één module. In het hoofdbestand van elke betrokken module staat een sectie "Wijziging in de indeling".

**Wat niet is gedaan:** de beschrijvingen zijn niet verhuisd of herschreven (vraag 6 is niet besloten). 12 van de 55 verplaatste bestanden worden in geen enkel functionaliteitsbestand van hun nieuwe module genoemd; die staan onderaan.

## Alle verplaatsingen

"Genoemd" is het aantal bestanden in `functionaliteiten/` van die module dat het bestand noemt.

| Bestand | Van | Naar | Genoemd in de oude module | Genoemd in de nieuwe module |
|---|---|---|---|---|
| `foto_verklein.py` | `notities` | `offertes` | 0 | 2 |
| `klanten/inkoop.mjs` | `klanten` | `orders-en-po` | 1 | 2 |
| `mail/cc-dagzin.js` | `mail-kern` | `mail-weging-en-concepten` | 1 | 0 |
| `manifest.json` | `schil` | `command` | 1 | 0 |
| `scripts/codex.mjs` | `uitrol-en-bewaking` | `samenwerking` | 1 | 5 |
| `scripts/concept-meting.mjs` | `uitrol-en-bewaking` | `mail-weging-en-concepten` | 1 | 0 |
| `scripts/deel.mjs` | `uitrol-en-bewaking` | `gedeeld-uit-whatsapp` | 1 | 1 |
| `scripts/droogloop-offertewijziging.mjs` | `uitrol-en-bewaking` | `mail-naar-werk` | 1 | 2 |
| `scripts/eigenaar-slot.mjs` | `uitrol-en-bewaking` | `identiteit` | 1 | 1 |
| `scripts/fit.mjs` | `uitrol-en-bewaking` | `prive` | 1 | 2 |
| `scripts/groei.mjs` | `uitrol-en-bewaking` | `prive` | 1 | 4 |
| `scripts/harvest-afkoppelen.mjs` | `uitrol-en-bewaking` | `harvest-en-overstap` | 1 | 2 |
| `scripts/harvest-betaald.mjs` | `uitrol-en-bewaking` | `facturen` | 1 | 1 |
| `scripts/hr-plusmin.mjs` | `uitrol-en-bewaking` | `hr-en-offboarding` | 1 | 1 |
| `scripts/hr-vul.mjs` | `uitrol-en-bewaking` | `hr-en-offboarding` | 1 | 1 |
| `scripts/idee.mjs` | `uitrol-en-bewaking` | `verslag-en-opnames` | 1 | 1 |
| `scripts/inkoop.mjs` | `uitrol-en-bewaking` | `inkoop` | 1 | 1 |
| `scripts/intake-droogloop.mjs` | `uitrol-en-bewaking` | `service` | 1 | 0 |
| `scripts/kantoor-bericht.mjs` | `uitrol-en-bewaking` | `kantoor-motor` | 1 | 0 |
| `scripts/kantoor-leads.mjs` | `uitrol-en-bewaking` | `kantoor-motor` | 1 | 2 |
| `scripts/kantoor.mjs` | `uitrol-en-bewaking` | `kantoor-motor` | 1 | 1 |
| `scripts/ketens.mjs` | `uitrol-en-bewaking` | `regels-en-ketens` | 1 | 2 |
| `scripts/klantmail.mjs` | `uitrol-en-bewaking` | `klantportaal` | 1 | 1 |
| `scripts/learning.mjs` | `uitrol-en-bewaking` | `learning` | 1 | 5 |
| `scripts/licentie-import.mjs` | `uitrol-en-bewaking` | `project-uitvoering` | 1 | 1 |
| `scripts/locatie.mjs` | `uitrol-en-bewaking` | `werknemers-en-locatie` | 1 | 1 |
| `scripts/mail-tekstherstel.mjs` | `uitrol-en-bewaking` | `mail-kern` | 1 | 0 |
| `scripts/mail.mjs` | `uitrol-en-bewaking` | `mail-kern` | 1 | 2 |
| `scripts/marketing.mjs` | `uitrol-en-bewaking` | `marketing-en-content` | 1 | 1 |
| `scripts/meldingen.mjs` | `uitrol-en-bewaking` | `vandaag-en-dag` | 1 | 0 |
| `scripts/neryx-box.mjs` | `uitrol-en-bewaking` | `project-documenten` | 1 | 1 |
| `scripts/offerte-versie-samenvoegen.mjs` | `uitrol-en-bewaking` | `offertes` | 1 | 0 |
| `scripts/oplevering.mjs` | `uitrol-en-bewaking` | `project-uitvoering` | 1 | 1 |
| `scripts/opvolgen.mjs` | `uitrol-en-bewaking` | `kansen` | 1 | 1 |
| `scripts/rinkel.mjs` | `uitrol-en-bewaking` | `rinkel` | 1 | 3 |
| `scripts/sales-import.mjs` | `uitrol-en-bewaking` | `kansen` | 1 | 1 |
| `scripts/salesapp.mjs` | `uitrol-en-bewaking` | `kansen` | 1 | 1 |
| `scripts/sleutel-mcp.mjs` | `uitrol-en-bewaking` | `geheimen-en-koppelingen` | 1 | 0 |
| `scripts/stemnotitie.mjs` | `uitrol-en-bewaking` | `verslag-en-opnames` | 1 | 1 |
| `scripts/strategie.mjs` | `uitrol-en-bewaking` | `prive` | 1 | 1 |
| `scripts/triage.mjs` | `uitrol-en-bewaking` | `service` | 1 | 0 |
| `scripts/uren.mjs` | `uitrol-en-bewaking` | `uren` | 1 | 1 |
| `scripts/verbouwing.mjs` | `uitrol-en-bewaking` | `prive` | 1 | 1 |
| `scripts/vraag.mjs` | `uitrol-en-bewaking` | `assistent-en-gesprek` | 1 | 0 |
| `scripts/webaanvraag.mjs` | `uitrol-en-bewaking` | `kansen` | 1 | 1 |
| `scripts/werk.mjs` | `uitrol-en-bewaking` | `service` | 1 | 2 |
| `scripts/werknemers.mjs` | `uitrol-en-bewaking` | `werknemers-en-locatie` | 1 | 1 |
| `werk/dubbel.mjs` | `service` | `projecten` | 0 | 2 |
| `werk/engineering.mjs` | `projecten` | `project-documenten` | 1 | 5 |
| `werk/overleg.mjs` | `projecten` | `service` | 4 | 0 |
| `werk/partner.mjs` | `service` | `projecten` | 0 | 1 |
| `werk/toets-klantoverzicht.mjs` | `service` | `projecten` | 0 | 1 |
| `werk/toets-partner.mjs` | `service` | `projecten` | 0 | 11 |
| `werk/werk.webmanifest` | `service` | `werk-scherm` | 0 | 2 |
| `werklijst-toets.mjs` | `command` | `mail-kern` | 0 | 1 |

## Nog niet beschreven in de nieuwe module

- `mail/cc-dagzin.js` (nu bij `mail-weging-en-concepten`, beschreven bij `mail-kern` in 1 bestanden)
- `manifest.json` (nu bij `command`, beschreven bij `schil` in 1 bestanden)
- `scripts/concept-meting.mjs` (nu bij `mail-weging-en-concepten`, beschreven bij `uitrol-en-bewaking` in 1 bestanden)
- `scripts/intake-droogloop.mjs` (nu bij `service`, beschreven bij `uitrol-en-bewaking` in 1 bestanden)
- `scripts/kantoor-bericht.mjs` (nu bij `kantoor-motor`, beschreven bij `uitrol-en-bewaking` in 1 bestanden)
- `scripts/mail-tekstherstel.mjs` (nu bij `mail-kern`, beschreven bij `uitrol-en-bewaking` in 1 bestanden)
- `scripts/meldingen.mjs` (nu bij `vandaag-en-dag`, beschreven bij `uitrol-en-bewaking` in 1 bestanden)
- `scripts/offerte-versie-samenvoegen.mjs` (nu bij `offertes`, beschreven bij `uitrol-en-bewaking` in 1 bestanden)
- `scripts/sleutel-mcp.mjs` (nu bij `geheimen-en-koppelingen`, beschreven bij `uitrol-en-bewaking` in 1 bestanden)
- `scripts/triage.mjs` (nu bij `service`, beschreven bij `uitrol-en-bewaking` in 1 bestanden)
- `scripts/vraag.mjs` (nu bij `assistent-en-gesprek`, beschreven bij `uitrol-en-bewaking` in 1 bestanden)
- `werk/overleg.mjs` (nu bij `service`, beschreven bij `projecten` in 4 bestanden)
