# Payroll: koppelingen

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat deze module ervan gebruikt of wat die van deze gebruikt | Vindplaats |
|---|---|---|
| `uren` | Leest `uur` (minuten, taak, notitie) en `uur_week` (weekstand voor de waarschuwing) | `payroll/payroll.mjs:169-172`, `payroll/payroll.mjs:234-238` |
| `ritten-en-reiskosten` | Importeert `kmBedrag`, `TARIEF_OP` en `VERVOER`; leest `rit` en `rit_tarief`. Rekent zoals het Ritten-overzicht | `payroll/payroll.mjs:13-14`, `payroll/payroll.mjs:22`, `payroll/payroll.mjs:176`, `ritten.mjs:17`, `ritten.mjs:144` |
| `declaraties` | Leest `declaratie` om bonnen te tonen. De declaratiebundel importeert `esc`, `kop`, `maandNaam`, `periodeNaam`, `periodeVan`, `tabel` en `teMaken` en stuurt de bonnen naar hetzelfde salarisbureau; de toets van Declaraties roept `payrollRonde` aan | `payroll/payroll.mjs:179-180`, `declaraties/bundel.mjs:22`, `declaraties/toets.mjs:28`, `declaraties/toets.mjs:161-172` |
| `mail-weging-en-concepten` | Maakt de voorstellen met `maakConcepten`; `zetInGmail` zet ze in Gmail; `naar-gmail.mjs` en `stapel.mjs` halen de PDF via `overzichtPdf` uit deze module | `server.mjs:176`, `server.mjs:2034`, `payroll/payroll.mjs:242`, `mail/naar-gmail.mjs:11`, `mail/naar-gmail.mjs:34-36`, `mail/stapel.mjs:324` |
| `mail-kern` | `metTransactie` voor de concepten; `once` keurt de sleutels; de mailbox en de rechten (`mailboxes`, `mailbox_grants`, `app_users`) | `server.mjs:177`, `mail/domain.mjs:39-40`, `payroll/payroll.mjs:165-166` |
| `command` | Toont het voorstel met de tag "uren voor payroll" | `app.js:4609`, `app.js:4775` |
| `facturen` | `maakPdf` zet de HTML om; `POPPINS` en `ASSETS` voor de opmaak; `eurTekst` voor bedragen | `payroll/payroll.mjs:20-21`, `server.mjs:199`, `factuur_pdf.mjs:125` |
| `achtergrond-en-ai` | Het register `elke` en de soort `regel` | `server.mjs:1740-1743`, `achtergrond.mjs:47` |
| `server` | Import, de taak en `EIGENAAR` | `server.mjs:175`, `server.mjs:316`, `server.mjs:2033-2040` |
| `toetsen-en-poorten` | `toetsdb.mjs` voor de toets; de toetsketen in `package.json` | `payroll/toets-gmail.mjs:7`, `package.json:18` |

## Extern

| Partij | Wat erheen gaat en wat terugkomt | Vindplaats |
|---|---|---|
| Gmail (van de eigenaar) | Een concept met tekst en PDF, via `zetInGmail` en de bestaande Gmail-koppeling; versturen doet de eigenaar zelf | `payroll/payroll.mjs:242`, `payroll/payroll.mjs:269`, `mail/naar-gmail.mjs:1-8` |
| Het salarisbureau | Na verzending door de eigenaar: de mail met de totalen en de PDF. De module zelf stuurt niets | `payroll/payroll.mjs:209-210` |

## Claude (MCP)

Geen MCP-tools van deze module gevonden; zoeken op `payroll` in de repo gaf geen MCP-bestand.
