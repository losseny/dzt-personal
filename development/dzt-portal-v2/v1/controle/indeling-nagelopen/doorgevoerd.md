# Indeling nagelopen: doorgevoerd op 21 december 2026

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Overzicht: [indeling-nagelopen.md](indeling-nagelopen.md).

**Besluit Losseny, 21 december 2026:** *"verdeel scripts per bestand en voer de 11 verplaatsingen door"*. Dat zijn vraag 1 en 2 uit het overzicht.

**Wat is gedaan (Claude, 21 december 2026):** in `scripts/indeling.py` zijn 55 bestanden verplaatst: 43 scripts uit `scripts/` en 12 andere bestanden (de 11 verplaatsingen; `werk/partner.mjs` ging samen met zijn toets). `aanpak/indeling.md` is opnieuw gemaakt en de controle vindt elk bestand van de repo bij precies één module. In het hoofdbestand van elke betrokken module staat een sectie "Wijziging in de indeling".

**Wat niet is gedaan:** de beschrijvingen zijn niet verhuisd of herschreven (vraag 6 is niet besloten). 12 van de 55 verplaatste bestanden worden in geen enkel functionaliteitsbestand van hun nieuwe module genoemd; die stonden onderaan en zijn later op 21 december 2026 beschreven (zie "Beschreven in de nieuwe module").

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

## Beschreven in de nieuwe module (21 december 2026)

Op verzoek van Losseny (*"beschrijf de 12 bestanden in hun nieuwe module"*) zijn de 12 bestanden die in hun nieuwe module nog nergens genoemd werden daar beschreven, door negen schrijvers (AI-agents, model Opus), elk bestand helemaal gelezen in de kopie op het meetpunt. De tabel "Alle verplaatsingen" hierboven toont de telling van voor dit werk.

| Bestand | Module | Functionaliteit |
|---|---|---|
| `mail/cc-dagzin.js` | `mail-weging-en-concepten` | [MLW-09](../../modules/mail-en-communicatie/mail-weging-en-concepten/functionaliteiten/acties/mlw-09-mailacties-keuren-en-vastleggen.md) |
| `mail/cc-dagzin.js` | `mail-weging-en-concepten` | [MLW-46](../../modules/mail-en-communicatie/mail-weging-en-concepten/functionaliteiten/acties/mlw-46-de-dag-uit-een-zin-lezen.md) |
| `manifest.json` | `command` | [CMD-46](../../modules/command-kantoor-en-assistent/command/functionaliteiten/opbouw-en-navigatie/cmd-46-command-op-het-beginscherm-van-het-toestel.md) |
| `scripts/concept-meting.mjs` | `mail-weging-en-concepten` | [MLW-21](../../modules/mail-en-communicatie/mail-weging-en-concepten/functionaliteiten/ai-concepten/mlw-21-de-automatische-conceptronde.md) |
| `scripts/intake-droogloop.mjs` | `service` | [SVC-65](../../modules/werk/service/functionaliteiten/supportmail/svc-65-droogloop-van-de-intake.md) |
| `scripts/kantoor-bericht.mjs` | `kantoor-motor` | [KTM-49](../../modules/command-kantoor-en-assistent/kantoor-motor/functionaliteiten/gesprek/ktm-49-een-bericht-van-buiten-in-het-gesprek-van-een-medewerker.md) |
| `scripts/mail-tekstherstel.mjs` | `mail-kern` | [MLK-55](../../modules/mail-en-communicatie/mail-kern/functionaliteiten/mailboxen-en-gmail/mlk-55-oude-berichten-eenmalig-tekst-en-bijlagen-herstellen.md) |
| `scripts/meldingen.mjs` | `vandaag-en-dag` | [VND-50](../../modules/command-kantoor-en-assistent/vandaag-en-dag/functionaliteiten/meldingen/vnd-50-de-bundels.md) |
| `scripts/meldingen.mjs` | `vandaag-en-dag` | [VND-51](../../modules/command-kantoor-en-assistent/vandaag-en-dag/functionaliteiten/meldingen/vnd-51-het-weekbericht.md) |
| `scripts/meldingen.mjs` | `vandaag-en-dag` | [VND-52](../../modules/command-kantoor-en-assistent/vandaag-en-dag/functionaliteiten/meldingen/vnd-52-urgent-tussendoor.md) |
| `scripts/meldingen.mjs` | `vandaag-en-dag` | [VND-53](../../modules/command-kantoor-en-assistent/vandaag-en-dag/functionaliteiten/meldingen/vnd-53-de-vertrekmelding.md) |
| `scripts/meldingen.mjs` | `vandaag-en-dag` | [VND-59](../../modules/command-kantoor-en-assistent/vandaag-en-dag/functionaliteiten/meldingen/vnd-59-de-stand-van-de-meldingen-lezen.md) |
| `scripts/offerte-versie-samenvoegen.mjs` | `offertes` | [OFF-26](../../modules/sales/offertes/functionaliteiten/importeren/off-26-import-vastleggen-en-automatisch-koppelen.md) |
| `scripts/offerte-versie-samenvoegen.mjs` | `offertes` | [OFF-40](../../modules/sales/offertes/functionaliteiten/importeren/off-40-twee-imports-samenvoegen-tot-versies.md) |
| `scripts/sleutel-mcp.mjs` | `geheimen-en-koppelingen` | [GEH-29](../../modules/platform/geheimen-en-koppelingen/functionaliteiten/geh-29-sleutel-mcp.md) |
| `scripts/triage.mjs` | `service` | [SVC-60](../../modules/werk/service/functionaliteiten/linear/svc-60-de-triagezeef-van-linear.md) |
| `scripts/vraag.mjs` | `assistent-en-gesprek` | [ASS-49](../../modules/command-kantoor-en-assistent/assistent-en-gesprek/functionaliteiten/vraag-dzt/ass-49-vraag-dzt-van-oktober-zetten-en-de-vragen-lijsten.md) |
| `werk/overleg.mjs` | `service` | [SVC-61](../../modules/werk/service/functionaliteiten/overleg/svc-61-een-update-vragen.md) |
| `werk/overleg.mjs` | `service` | [SVC-62](../../modules/werk/service/functionaliteiten/overleg/svc-62-een-gevraagde-update-geven.md) |
| `werk/overleg.mjs` | `service` | [SVC-63](../../modules/werk/service/functionaliteiten/overleg/svc-63-een-overdracht-van-werk-plannen-en-bijstellen.md) |
| `werk/overleg.mjs` | `service` | [SVC-64](../../modules/werk/service/functionaliteiten/overleg/svc-64-een-overdracht-uitvoeren.md) |

Wat de schrijvers daarbij vonden:

- **De oude beschrijving van `mail/cc-dagzin.js` (MLK-54) klopte niet met de code:** de regelnummers van vijf functies en constanten waren onderling verwisseld en drie functies stonden als gebruikt terwijl de repo ze niet aanroept. De nieuwe beschrijving staat in MLW-46. De mechanische controle zag dit niet, want de genoemde regels bestaan wel.
- **De oude beschrijvingen van `werk/overleg.mjs` (PRJ-51 tot en met PRJ-54) en `manifest.json` (SCH-40) klopten**; de nieuwe vullen ze aan.
- **`scripts/vraag.mjs` bedient het oude Vraag DZT** (`kantoor/vraag.mjs`, module `kantoor-motor`) en niet `vraagdzt/`. Het staat in de indeling bij `assistent-en-gesprek` en is daar beschreven als ASS-49. Dit hangt samen met vraag 3 in [indeling-nagelopen.md](indeling-nagelopen.md) (waar hoort `kantoor/vraag.mjs`).
- In de drie oude beschrijvingen (PRJ-51 tot en met 54, MLK-54, SCH-40) staat nu bovenaan een alinea "Verplaatst" met een link naar de nieuwe plek; de oude tekst is blijven staan.

## Stand van voor 21 december 2026: nog niet beschreven in de nieuwe module

Alle twaalf zijn inmiddels beschreven (zie hierboven).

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

## Tweede ronde: vraag 3 tot en met 6 (21 december 2026)

**Besluit Losseny, 21 december 2026:** *"alles klopt"* op het advies van Claude bij vraag 3 tot en met 6. Bij `voorstel-toets.mjs` liet Losseny de keuze aan Claude (*"kies de meest logische"*). Claude koos `mail-weging-en-concepten`, omdat die module de conceptvoorstellen beschrijft en de toets al bij zes functionaliteiten noemde.

**Wat is gedaan:** de toewijzing in `scripts/indeling.py` is aangepast door Claude. De beschrijvingen zijn verwerkt door twee schrijvers (AI-agents, model Opus); elk verplaatst bestand is helemaal gelezen in de kopie op het meetpunt. Volgens vraag 6 is de oude beschrijving weggehaald en staat er alleen een verwijzing; zo'n verwijzing telt niet meer mee als functionaliteit.

| Bestand | Van | Naar | Oud, nu een verwijzing | Nieuw of aangevuld |
|---|---|---|---|---|
| `jedag.js` | `command` | `vandaag-en-dag` | CMD-42, CMD-43, CMD-44 | VND-60 tot en met VND-67 (nieuw, map `functionaliteiten/jedag/`) |
| `kantoor/dashboardkeuze.mjs`, `kantoor/toets-dashboardkeuze.mjs` | `kantoor-hulp` | `home` | KTH-35, KTH-36 | HOM-70, HOM-71 (aangevuld) |
| `kantoor/vraag.mjs`, `kantoor/dzt-voor-het-team.md` | `kantoor-motor` | `assistent-en-gesprek` | KTM-46 | ASS-50 (nieuw) |
| `mail/offertewijziging.mjs` | `mail-naar-werk` | `mail-weging-en-concepten` | MLN-34, MLN-35, MLN-36 | MLW-47, MLW-48, MLW-49 (nieuw) |
| `voorstel-toets.mjs` | `offertes` | `mail-weging-en-concepten` | geen (alleen genoemd in de afbakening en de toetsen) | de toetsen van mail-weging-en-concepten per blok |

`werk/aanvulling.mjs`, `werk/toets-template.mjs` en de drie bestanden van de takenlijst in `vandaag/` zijn gebleven waar ze waren.

### Wat de schrijvers in de code vonden dat niet klopte met de oude beschrijving

- **De knop Vraag Chief op de Je dag-kaart doet niets** (oud CMD-43, nu VND-60 en knelpunt 19 van vandaag-en-dag): op `jedag.js:37` staat een commentaar midden in de aanroep van de knop, waardoor de eigenschappen van de knop, ook `onclick`, geen code zijn. Met `GEEN_CHAT = true` (`app.js:84`) wordt de knop ook niet getekend.
- **Het dagplan** (oud CMD-34): verschijnt ook na het sporten en alleen op een kantoor-, klant- of trainingsdag (`jedag.js:400-403`), niet alleen in de ochtend.
- **Toetsen die als onbekend of ontbrekend stonden** blijken er wel te zijn: `kortOpening` in `vandaag/toets-moment.mjs:1146-1157`; het dagplan in `vandaag/toets-moment.mjs:366-921`; `voerWijzigingUit` in `kantoor/toets-prijsaanvraag.mjs:399-426`; de dashboardkeuze zit in de keten (`package.json:18`).
- **Regelnummers van toetsblokken** in `command/toetsen.md` en `vandaag-en-dag/toetsen.md` en een vindplaats in HOM-70 (`kantoor/dashboardkeuze.mjs:50` is commentaar; de code staat op `:59-62`) zijn rechtgezet.
- **Het strategiestuk voor Vraag DZT** (oud KTM-46): de eerste regel zegt op het meetpunt `goedgekeurd: ja` (`kantoor/dzt-voor-het-team.md:1`), dus het gaat mee; de toets eist dat (`kantoor/toets-vraag.mjs:13`). Ontbrak ook: de vrager ziet het antwoord van een schaduwvraag nooit (`kantoor/vraag.mjs:144`); de vraag wordt eerst bewaard en daarna beantwoord (`kantoor/vraag.mjs:169`).
- **De offertewijziging** (oud MLN-35 en MLN-36): het zijn de laatste vier berichten van het gesprek in beide richtingen, niet vier klantberichten (`mail/offertewijziging.mjs:175`, `:201`); de prijsaanvraag moet na het vroegste bericht van het hele gesprek staan en in dezelfde mailbox (`:160`, `:163`); de controle op een open concept gaat per concept in een eigen gesprek (`:243`).
- **`voorstel-toets.mjs`** laadt geen enkel bestand van offertes (`voorstel-toets.mjs:19-22`); de open vraag daarover bij offertes is daarmee beantwoord.
