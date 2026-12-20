# Ritten en reiskosten: koppelingen

**Module:** [Ritten en reiskosten](ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

### Wat deze module van een andere gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| Uren | `weekOpen` (het weekslot) en `amsterdamDatum`; `agendaSuggesties` en `fysiekePlek` voor Ritten nalopen | `ritten.mjs:15`, `ritnalopen.mjs:11` |
| Uren | De tabel `uur_week` (goedgekeurde week) en `uur` met de taak `Travel hours` | `ritten.mjs:53`, `ritnalopen.mjs:46-51`, `reiskosten.mjs:207-211` |
| Uren | Het scherm `#uren` van Command (waar het blok Reizen in staat) en de wachtrij van Command (URN-42, URN-45) | `app.js:816`, `app.js:5096` |
| Server | De routes komen in de router via `maakRitRoutes`, `maakRitNalopenRoutes`, `maakVertrekRoutes` en `maakReiskostenRoutes`; `UREN_PAD`, `WERK_PAD`, `STAGIAIR_ROUTES`, `PORTAAL_EIGENAAR_ROUTES`; `/ritten-schermen.js` in `STATISCH` | `server.mjs:42-48`, `server.mjs:946`, `server.mjs:950`, `server.mjs:952`, `server.mjs:955`, `server.mjs:239`, `server.mjs:250`, `server.mjs:303`, `server.mjs:330`, `server.mjs:1217` |
| Identiteit | `EIGENAAR` en `GELD_RECHT` (tarieven alleen voor de eigenaar) | `server.mjs:316`, `server.mjs:321-322`, `server.mjs:524` |
| Server (`hulp.mjs`) | `Fout`, `audit`, `corrigeerbaar`, `eis`, `isDatum`, `isId`, `mag`; module per persoon uit | `ritten.mjs:11`, `hulp.mjs:47`, `hulp.mjs:74` |
| Bank en AMEX | `pasRegelsToe` (`bank.mjs`), `REISACHTIG`, `agendaProjecten`, `deelIn`, `voorstelRonde` (`amex/amex.mjs`), `leesAfschrift`, `pdfWoorden` (`amex/pdf.mjs`) | `ritten.mjs:12-14` |
| Declaraties | `SOORT` (de bonsoorten); de bonnen in overzicht, export en reiskosten; het koppelen van een parkeerbon; `GET /api/bonakkoord` in het overzicht | `reiskosten.mjs:19`, `ritten.mjs:158-163`, `ritten.mjs:270-273`, `app.js:1867`, `ritten/schermen.js:108` |
| Mail naar werk | `VRIJ` (privé in de agenda), `maakGesprekTodo`; het werkblok via `werkblokVoorstel` en `zetWerkblok` | `reiskosten.mjs:15-16`, `server.mjs:1927-1931` |
| Vandaag en dag | `dagVan` (de dag in Nederlandse tijd); de agendalezer `agenda` en `leesAgenda` | `vertrekadres.mjs:14`, `server.mjs:946`, `server.mjs:950`, `server.mjs:1932` |
| Geheimen en koppelingen | `leesGeheim` voor de sleutel van de routedienst; het script `sleutel-routes.mjs` zet hem | `vertrekadres.mjs:12`, `sleutel-routes.mjs:1-24` |
| Projecten (Werk) | Het vak en de tab Reiskosten staan op de projectpagina in `werk/scherm.js` | `werk/scherm.js:2247`, `werk/scherm.js:3793`, `werk/scherm.js:3831` |
| Schil | Het portaalmenu linkt naar `/urenapp#ritten`; `h`, `vul` en `toast` komen uit `dzt-schil.js` | `dzt-schil.js:683`, `ritten/schermen.js:5` |

### Wat een andere module van deze gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| Uren | De Uren-app schrijft de rit bij een uur zelf in `rit` (met `reis` en `doel`) via `POST /api/urenstuk` en leest `GET /api/ritten`, `GET /api/ritafstand` en `GET /api/mijnvertrekadres`; de reisrij en de reisvraag staan in de module Uren (URN-24, URN-28, URN-34, URN-35, URN-36); het rapport toont de km-vergoeding met `TARIEF_OP` en `kmBedrag` (URN-37) | `urenapp/routes.mjs:15`, `urenapp/urenapp.js:288`, `urenapp/urenapp.js:291`, `urenapp/urenapp.js:945` |
| Uren | Een uur weghalen in Command haalt de rit met `agenda_id = 'uur:<id>'` mee | `server.mjs:728` |
| Uren (MCP) | `urenmcp/mcp.mjs` leest `rit` (km en of er een reis is) | `urenmcp/mcp.mjs:392`, `urenmcp/mcp.mjs:409` |
| Facturen | `openRitten` en `kmBedrag` voor de regel Reiskosten in het factuurvoorstel; `factuur_regel.rit_id` | `facturen.mjs:16`, `facturen.mjs:193` |
| Payroll | `kmBedrag`, `TARIEF_OP`, `VERVOER`; leest `rit` per maand | `payroll/payroll.mjs:22`, `payroll/payroll.mjs:177` |
| Declaraties | `MET_AUTO` en `koppelAmex`; controleert de rit bij een parkeerbon; schrijft `reis_plek` | `declaraties.mjs:10`, `declaraties.mjs:69`, `declaraties.mjs:105-106` |
| Bank en AMEX | Leest `rit.amex_id` en `rit.project_id` om AMEX-regels in te delen; leest `reis` en `reis_boeking`; het blok AMEX op Geld gebruikt `POST /api/amexinvoer` | `amex/amex.mjs:116`, `sales/schermen.js:1182` |
| Vandaag en dag | Open toont "Rit vastleggen" voor een voorbije afspraak zonder rit; Command opent dan het ritvenster; `dag/voorbereiding.mjs` leest de laatste bestemming bij een titel; `dag/routes.mjs` gebruikt `echteRoute` | `vandaag/open.mjs:357`, `app.js:7748-7751`, `dag/voorbereiding.mjs:64`, `dag/routes.mjs:18` |
| Mail naar werk | Het planblok leest het vertrekadres van een gebruiker en gebruikt `echteRoute` en `MAX_ROUTES_PER_DAG` | `mail/planblok.mjs:25`, `mail/planblok.mjs:276` |
| Uren (import) | `csvRijen` voor de urenimport | `urenimport.mjs:16` |

## Extern

| Dienst | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| Google Routes (`routes.googleapis.com/directions/v2:computeRoutes`) | Begin (adres of punt) en eind, vervoer auto, regio NL, eventueel vertrektijd; de sleutel in een kop | Afstand, duur, duur zonder verkeer, eindpunt | `vertrekadres.mjs:29-41` |
| Amex | Niets; de eigenaar uploadt een CSV of PDF | | `ritten.mjs:384-390` |
| Gmail | Niets rechtstreeks; de automaat leest mail die al in het portaal staat | | `reiskosten.mjs:82-87` |

## Claude (MCP)

Deze module heeft zelf geen MCP-tool. De tool `reis_schrijven` in `urenmcp/mcp.mjs` zet de reis bij een klantuur, met een rit en km, via de route `POST /api/urenreis` van de module Uren en leest daarna `rit.km_hm` (`urenmcp/mcp.mjs:1092-1099`, `urenmcp/mcp.mjs:386-393`). Die tool hoort bij de Team-MCP (`urenmcp/`) en wordt daar beschreven.
