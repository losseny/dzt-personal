# Module: HR en offboarding

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

Afspraak voor deze module: van HR en Offboarding staat hier alleen wat het scherm kan en wie erbij mag. Geen inhoud van mappen of
van de Notion-pagina en geen namen. Waar de code een naam hard bevat, staat alleen de vindplaats met "namen niet overgenomen".

## Wat het is

Twee onderdelen die alleen de eigenaar ziet. **HR** is een map per medewerker met acht mappen (Dossier, Leerdoelen, Afspraken,
Gesprekken, Acties, Documenten, Pluspunten en Minpunten), items met een optioneel bestand, de gegevens van de medewerker (ook
contracturen en verlofrecht) en harde cijfers uit andere modules; het scherm staat in het portaal op `/#hr` en `/#hr/<id>`
(`portaal/portaal.js:2795`, `portaal/portaal.js:2798`) en Claude kan er lokaal in lezen en schrijven (`mcp-tools.mjs:652`).
**Offboarding** is één scherm in Command (`/command#offboarding`) dat een Notion-pagina over een overdracht leest, daaruit een
stoplicht, deadlines, de taken van deze week, een productmatrix en een logboek rekent en alleen het vinkje van één taak in Notion
terugschrijft (`offboarding/kern.mjs:1-12`, `offboarding/routes.mjs:1-13`).

## Afbakening en bestanden

Erbij: de routes van `hr/` en `offboarding/`, de rekenregels en de keuring, de cijfers van HR, de schermen `#hr` en `#offboarding`,
de MCP-tools `hr_lezen` en `hr_schrijven`, de uurlijkse lezing van de Notion-pagina, de rode teller en de chip van Offboarding.

Niet erbij (zie [koppelingen](koppelingen.md)): verlof (leest de contracturen en het verlofrecht uit `hr_medewerker`), uren, werk,
Learning, seizoen en check-in (bronnen van de cijfers), de Notion-sleutel (`notion-cc`), het tweede slot van de eigenaar, het menu
(`dzt-schil.js`), de opbouw van Command (`app.js`) en het portaal (`portaal/portaal.js`) als geheel.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `hr/routes.mjs` | De zeven routes van HR, de poort, de audit | 149 |
| `hr/kern.mjs` | Keuring van medewerker, item en bestand; de lijsten van mappen, soorten, status en categorieën; `standRegel` | 108 |
| `hr/cijfers.mjs` | De harde cijfers per medewerker (`leesCijfers`, `telVenster`) | 96 |
| `hr/toets.mjs` | Moduletoets van HR | 165 |
| `offboarding/kern.mjs` | De Notion-pagina omzetten in een model (`leesPagina`) en het scherm rekenen (`beeld`) | 191 |
| `offboarding/routes.mjs` | De twee routes, de lezing (`ververs`) en de ronde (`offboardingRonde`) | 120 |
| `offboarding/scherm.js` | Het scherm `#offboarding` en de chip op Je dag | 183 |
| `offboarding/toets.mjs` | Moduletoets van Offboarding | 322 |
| `offboarding/fixture-pagina.json` | De blokken van de Notion-pagina als vaste invoer voor de toets en de proef | 4178 |
| `portaal/portaal.js` | De schermen `hrScherm`, `hrMap`, `hrCijfers` en de router | 2515-2755, 2795-2798 (deel) |
| `server.mjs` | Import en aanroep van de routes, sloten, geen bon, grootte van de invoer, `/api/ik`, STATISCH, de ronde | (deel) |
| `app.js` | Offboarding in de lijst van schermen, de teller, het overzicht en de chip | (deel) |
| `dzt-schil.js` | HR en Offboarding in het portaalmenu | (deel) |
| `mcp-tools.mjs` | `hr_lezen`, `hr_schrijven`, `heeftPersoonsnummer` | 641-708 (deel) |
| `scripts/hr-vul.mjs` | Een HR-map vullen uit een JSON-bestand | 38 |
| `scripts/hr-plusmin.mjs` | Bestaande items overzetten naar plus en min | 33 |
| `migraties/1323-hr.sql` | `hr_medewerker`, `hr_item`, rechten zonder DELETE | 51 |
| `migraties/1333-hr-plus-min.sql` | Mappen `plus` en `min`, kolom `categorie` | 9 |
| `migraties/1550-verlof.sql` | `contract_min` en `verlofrecht_min` op `hr_medewerker` | (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:54`, `server.mjs:196` (import), `server.mjs:304`
(`PORTAAL_EIGENAAR_ROUTES` voor HR), `server.mjs:392-393` (`AGENT_NOOIT`), `server.mjs:669` (`ik.offboarding`, `ik.command`),
`server.mjs:961` en `server.mjs:994-995` (de routes), `server.mjs:1137` (geen bon voor HR), `server.mjs:1199` (STATISCH
`/offboarding-scherm.js`), `server.mjs:1621` (grootte van de invoer), `server.mjs:2272-2273` (de ronde); `app.js:254-255`, `app.js:345-346`,
`app.js:554`, `app.js:3661-3662`; `index.html:1886`; `dzt-schil.js:687`, `dzt-schil.js:690`, `dzt-schil.js:697`; `achtergrond.mjs:44`;
`mcp-tools.mjs:53-54`, `mcp-tools.mjs:74`; `mcp.mjs:274`; `portaal/portaal.js:2517-2755`, `portaal/portaal.js:2795`, `portaal/portaal.js:2798`.

Gelezen, helemaal: `hr/routes.mjs`, `hr/kern.mjs`, `hr/cijfers.mjs`, `offboarding/kern.mjs`, `offboarding/routes.mjs`,
`offboarding/scherm.js`, `scripts/hr-vul.mjs`, `scripts/hr-plusmin.mjs`, `migraties/1323-hr.sql`, `migraties/1333-hr-plus-min.sql`.

Gelezen, deels: `hr/toets.mjs` (1-63 en de beweringen 65-165), `offboarding/toets.mjs` (de kopregels van de blokken en 184-192);
`portaal/portaal.js` (12, 2515-2800); `mcp-tools.mjs` (53-54, 69-74, 636-708); `server.mjs` (54, 196, 258-310, 316, 388-393, 669,
961, 994-995, 1135-1140, 1195-1200, 1258, 1400-1404, 1550-1552, 1619-1621, 1718-1721, 2268-2273); `app.js` (161-175, 250-256, 343-347,
548-555, 3658-3663, 5088-5093); `dzt-schil.js` (680-701); `migraties/1550-verlof.sql` (7-13); `fit/routes.mjs:17`; `hulp.mjs` (5, 18-20);
`eigenaarslot/slot.mjs` (28-43); `verlof/routes.mjs` (136-138); `verlof/beheer.mjs` (12-16); `scripts/proef.mjs` (279-281, 396-398);
`CLAUDE.md` (1839-1866, 2034, 3528-3533, 3858-3864, 3876-3880); `docs/FRONTEND_BACKEND_CONTRACT.md` (71, 195);
`docs/command-naar-portaal-19dec.md:25`; `package.json` (18, 23, 169).

Niet gelezen: de inhoud van `offboarding/fixture-pagina.json` (alleen het begin, om de vorm te zien; de inhoud is HR); de bronnen van
de cijfers zelf (`werk/signalen.mjs`, `seizoen/routes.mjs`, `learning/stof.mjs`, `mail/stil.mjs`, `mail/planblok.mjs`), alleen hun
naam en regel van export; `mcp.mjs` buiten regel 274.

## Wie mag wat

Er is geen apart recht voor HR of Offboarding. De poort is in beide gevallen `isFitEigenaar` zonder agent.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar: recht `cc.eigenaar` en een e-mailadres gelijk aan `EIGENAAR`, niet de agent | Alles van HR en Offboarding | `hr/routes.mjs:30`, `offboarding/routes.mjs:75`, `fit/routes.mjs:17`, `server.mjs:316` (e-mailadres hard in de code, niet overgenomen) |
| Ieder ander, ook een andere admin | Niets: elke route geeft 404 `onbekend` | `hr/routes.mjs:30`, `offboarding/routes.mjs:75`; toets `hr/toets.mjs:92-94`, `offboarding/toets.mjs:184-188` |
| De agent (ook met het e-mailadres en het recht van de eigenaar) | Nooit: `AGENT_NOOIT` op `hr`, `hritem` en `offboarding`; de poort weigert `ik.agent` | `server.mjs:392-393`, `hr/routes.mjs:30`, `offboarding/routes.mjs:75`; toets `offboarding/toets.mjs:246` |
| De eigenaar op het portaaladres | HR via `PORTAAL_EIGENAAR_ROUTES`; Offboarding via de API en de schil van Command op het portaal | `server.mjs:304`, `server.mjs:1258`, `server.mjs:1404`, `server.mjs:1550` |
| De eigenaar met het tweede slot dicht | Het e-mailadres wordt vervangen en rechten met `hr.` vallen weg; de poort laat hem dan niet door | `eigenaarslot/slot.mjs:32`, `eigenaarslot/slot.mjs:43`; toets `eigenaarslot/toets.mjs:120-124` |
| Claude in het eigen gesprek van de eigenaar (lokale MCP) | Lezen en schrijven in HR via `hr_lezen` en `hr_schrijven`; niet in de koppeling op afstand | `mcp-tools.mjs:53-54`, `mcp-tools.mjs:74`, `mcp.mjs:274` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| HRO-01 | Het overzicht van de HR-mappen | aan | [hro-01-het-overzicht-van-de-hr-mappen.md](functionaliteiten/hro-01-het-overzicht-van-de-hr-mappen.md) |
| HRO-02 | Een map maken | aan | [hro-02-een-map-maken.md](functionaliteiten/hro-02-een-map-maken.md) |
| HRO-03 | Een map openen | aan | [hro-03-een-map-openen.md](functionaliteiten/hro-03-een-map-openen.md) |
| HRO-04 | De gegevens van een medewerker wijzigen | aan | [hro-04-de-gegevens-van-een-medewerker-wijzigen.md](functionaliteiten/hro-04-de-gegevens-van-een-medewerker-wijzigen.md) |
| HRO-05 | Een item toevoegen | aan | [hro-05-een-item-toevoegen.md](functionaliteiten/hro-05-een-item-toevoegen.md) |
| HRO-06 | Een item wijzigen of op klaar zetten | aan | [hro-06-een-item-wijzigen-of-op-klaar-zetten.md](functionaliteiten/hro-06-een-item-wijzigen-of-op-klaar-zetten.md) |
| HRO-07 | Een item weghalen en terugzetten | aan | [hro-07-een-item-weghalen-en-terugzetten.md](functionaliteiten/hro-07-een-item-weghalen-en-terugzetten.md) |
| HRO-08 | Een bestand bij een item | aan | [hro-08-een-bestand-bij-een-item.md](functionaliteiten/hro-08-een-bestand-bij-een-item.md) |
| HRO-09 | Plus- en minpunten | aan | [hro-09-plus-en-minpunten.md](functionaliteiten/hro-09-plus-en-minpunten.md) |
| HRO-10 | De harde cijfers en de stand op één regel | aan | [hro-10-de-harde-cijfers-en-de-stand.md](functionaliteiten/hro-10-de-harde-cijfers-en-de-stand.md) |
| HRO-11 | Claude leest en schrijft in HR | aan (alleen de lokale MCP) | [hro-11-claude-leest-en-schrijft-in-hr.md](functionaliteiten/hro-11-claude-leest-en-schrijft-in-hr.md) |
| HRO-12 | Een map vullen of punten overzetten met een script | aan (opdrachtregel) | [hro-12-een-map-vullen-of-punten-overzetten-met-een-script.md](functionaliteiten/hro-12-een-map-vullen-of-punten-overzetten-met-een-script.md) |
| HRO-13 | HR in het menu en de toegang | aan | [hro-13-hr-in-het-menu-en-de-toegang.md](functionaliteiten/hro-13-hr-in-het-menu-en-de-toegang.md) |
| HRO-14 | Het offboardingscherm | aan | [hro-14-het-offboardingscherm.md](functionaliteiten/hro-14-het-offboardingscherm.md) |
| HRO-15 | De Notion-pagina lezen en omzetten | aan | [hro-15-de-notion-pagina-lezen-en-omzetten.md](functionaliteiten/hro-15-de-notion-pagina-lezen-en-omzetten.md) |
| HRO-16 | Het stoplicht, de deadlines en de werkdagen | aan | [hro-16-het-stoplicht-de-deadlines-en-de-werkdagen.md](functionaliteiten/hro-16-het-stoplicht-de-deadlines-en-de-werkdagen.md) |
| HRO-17 | Verversen en de laatste geslaagde lezing | aan | [hro-17-verversen-en-de-laatste-geslaagde-lezing.md](functionaliteiten/hro-17-verversen-en-de-laatste-geslaagde-lezing.md) |
| HRO-18 | De uurlijkse ronde | aan | [hro-18-de-uurlijkse-ronde.md](functionaliteiten/hro-18-de-uurlijkse-ronde.md) |
| HRO-19 | Een taak afvinken of weer openzetten in Notion | aan | [hro-19-een-taak-afvinken-of-weer-openzetten.md](functionaliteiten/hro-19-een-taak-afvinken-of-weer-openzetten.md) |
| HRO-20 | Rood in het menu en de chip op Je dag | aan | [hro-20-rood-in-het-menu-en-de-chip-op-je-dag.md](functionaliteiten/hro-20-rood-in-het-menu-en-de-chip-op-je-dag.md) |
| HRO-21 | Offboarding in het menu en de toegang | aan | [hro-21-offboarding-in-het-menu-en-de-toegang.md](functionaliteiten/hro-21-offboarding-in-het-menu-en-de-toegang.md) |

Routes gedekt: 9 van 9 (`hr/routes.mjs`: 7, `offboarding/routes.mjs`: 2).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Wat de module altijd afdwingt of nooit doet | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Vlaggen, vaste grenzen en wat op het toestel staat | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, extern en Claude | [koppelingen.md](koppelingen.md) |
| Besluiten en herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |

Geen bestand `offline-en-toestellen.md`: niets van deze module staat op het toestel. HR staat niet in de paden die het portaal mag
bewaren (`portaal/portaal.js:12`) en Offboarding staat in `NIET_LOKAAL` (`offboarding/scherm.js:5`); zie
[flags-en-instellingen.md](flags-en-instellingen.md).

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/hr-plusmin.mjs` | `uitrol-en-bewaking` | 1 | 1 |
| `scripts/hr-vul.mjs` | `uitrol-en-bewaking` | 1 | 1 |
