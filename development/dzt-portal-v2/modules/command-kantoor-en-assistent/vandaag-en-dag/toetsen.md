# Vandaag en dag: toetsen

**Module:** [Vandaag en dag](vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

"In de keten" volgt `inventaris/toetsen.md`. Van de toetsbestanden zijn alleen de koppen van de blokken gelezen.

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `vandaag/toets.mjs` | ja | Todo's (privé, open, volgorde, alleen de eigenaar), teDoen, de offline-overlay, werkitems als bron, herhaalmails, `dashboard` en `werkDashboard`, Doorzetten, Je dag (`vandaag/dag.mjs`), de groepen, `GET /api/open`, tickets stil, het startscherm, Herinner me en Later, wie het doet, rust op het startscherm, context per mail, de autostand, naar huis, spraak, de weging (`vandaag/toets.mjs:1`, `vandaag/toets.mjs:37-1526`) |
| `vandaag/toets-moment.mjs` | nee (draait mee met `vandaag/toets.mjs`, `vandaag/toets-moment.mjs:3`) | Dagsoort, moment, de zaak van een werkblok, privé, `GET /api/moment`, `GET /api/dagtitels`, onderweg zonder reisblok, weer op de reisbestemming, de opening van Chief (`vandaag/toets-moment.mjs:28-189`) |
| `dag/toets.mjs` | ja | `plaatsUit`, venster en weer, agenda en vertrek, klant, `GET /api/dag` met nepbronnen, het geheugen, fouten, een reisblok (`dag/toets.mjs:13-234`) |
| `dag/toets-reis.mjs` | nee (draait mee met `dag/toets.mjs`, `dag/toets-reis.mjs:2`) | Datum en tijd, de drie lezers, `herken`, HTML-mails, bijlagen, `pasLink`, `lijktReis` |
| `dag/toets-werkblok.mjs` | nee | `werkblokUit`, `standItems`, `WERKBLOK_SQL` en `GET /api/dag` tegen een database |
| `dag/toets-denktank.mjs` | nee | `metRaming`, `officieel`, de vaste vragen, `kiesSoort`, `uitkomst`, opslag en `GET /api/denktank` |
| `dag/toets-agendapunt.mjs` | ja | De pure delen van de achtergrond bij een agendapunt |
| `meldingen/toets.mjs` | ja | Bundels, weekbericht, urgent, geen inhaalgolf, pauze, stille uren, budget, stuurfouten, facturen in de ochtend (`meldingen/toets.mjs:1-411`) |
| `vandaag/takenlijst.mjs` (eigen blok) | `[onbekend]`; de inventaris noemt het bestand apart ([inventaris/toetsen.md](../../../inventaris/toetsen.md), regel 174) | Volgorde, prio en links van `takenlijst` (`vandaag/takenlijst.mjs:90-116`) |

## Niet gedekt, voor zover te zien

- `POST /api/takenlijst`, de pagina `/tekst` en `vandaag/tekst.js`.
- `POST /api/todo` met `nieuw`, `gesprek` en `zet`.
- `GET /api/overzicht`, `GET /api/qr`, `GET /api/lijst`, `GET /api/tegel`, `POST /api/afstand`, `POST /api/voorbereiding`, `GET/POST /api/meeting`, `GET /api/klantbriefing/:id`, `GET/POST /api/meetingvoorbereiding`, `GET /api/routesteller`: geen blokkop gevonden.
- `klaargezet.mjs`, `agenda.mjs` en `voorbereiding.mjs` (de hoofdmap): geen toets in de bestanden van deze module gevonden.
- De vertrekmelding: `[onbekend]` welk blok van `meldingen/toets.mjs` hem dekt.
- `scripts/meldingen.mjs` (VND-59 en de schakelaars in VND-50 tot en met VND-53): geen toets gevonden die het script noemt.
