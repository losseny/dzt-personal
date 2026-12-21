# Klanten: toetsen

**Module:** [Klanten](klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `klanten/toets.mjs` (`npm run toets:klanten`) | ja (`package.json:18`, `package.json:122`) | Logo's (interne adressen, iconen, type, regel 10 en verder); inkoop puur (`orderTabel`, `inkoopRegel`); per afspraak de klant (regel 91); met een nagebootste Notion, agenda en Linear: mail per grant (190), todo's (221), kansen uit de database (233), overzicht (245), Je dag alleen in het proces (255), profiel per locatie (268), inkoop (279), finance zonder vrije notities (289), laatste contact (297), Opvolgen zonder automaten (310), loopt via (318), integratorkaart (328), koppelen (340), Notion faalt (346), Linear faalt (354), inkoop na de overstap (363), de klantkaart van het team met offertes, projectdocumentatie, onderhoud, rapport en webpagina (418-480), lijst en stagiair (481-500), PostgreSQL gelijk aan Notion en bijwerken (502-553) |
| `klanten/toets-crm.mjs` | ja (`package.json:18`) | Ids van de bronnen gelijk (17), het filter (21), tier uit Care (32), import uit het archief (39-86), vlag uit of aan (68), opnieuw importeren (82), een profiel bij de eerste wijziging (87), schrijven zonder vlag (92), één klantrecord (96-131), migratie 1216 heen en terug (132) |
| `klanten/toets-documenten.mjs` (`npm run toets:documenten`) | ja (`package.json:18`, `package.json:56`) | `voorstelUit` (6-15), de klantreis puur (17-40), `schoneHtml` (59), de leesronde van de klantreis (69), rapport erin alleen de eigenaar (77), niet dubbel (85), lezen (90), zicht (101-118), verwijderen (119) |
| `klanten/toets-nieuw.mjs` (`npm run toets:nieuweklant`) | ja (`package.json:18`, `package.json:109`) | De regels puur (14), alleen de eigenaar en schaduw toont niets (58), Maak klant via de integrator met project (70), Hoort bij en Nee (84), uit is weg (95) |
| `toets.mjs` (de hoofdtoets) | ja (`package.json:18`) | `POST /api/klanten` in de rechtenmatrix (353); `PUT /api/klanten/:id` met factuurgegevens, juridische naam, KvK, taal en factuurmail (653-659, 903-906, 1944-1945) |
| `werk/toets-nieuwproject.mjs` | ja (`package.json:18`) | Klanten samenvoegen (88-106) |
| `beveiliging/toets.mjs` | ja (`package.json:18`) | Technisch contact (231-232) |
| `urenmcp/toets.mjs` | ja (`package.json:18`) | `klanten_lijst`, `klant_kaart` (630-641), `klant_aanmaken` (643-659), `klant_feiten` (666-681) |

De regelnummers in de kolom Wat het dekt zijn de kopregels van de blokken in het toetsbestand; elke bewering binnen een blok is niet nagelopen.

## Wat de toetsen niet dekken, voor zover te zien

- De projectstand per locatie op het profiel in Command (KLA-06): geen blok gevonden in `klanten/toets.mjs`.
- `POST /api/werkklant/:id/documentzicht` (KLA-23): geen toets gevonden die de route aanroept; `magZichtSql` wordt wel getoetst (`klanten/toets-documenten.mjs:107`).
- `GET /api/werkklant/:id/logo` (KLA-30) en de vorm van de laatste vijf tickets (KLA-28): geen toets gevonden.
- `importKoppeling` (KLA-37): geen directe toets; de afnemers gebruiken een nagebootste koppeling (`toets-offerte-uit-mail.mjs:227`, `werk/toets-a.mjs:167`).
- De schermen in `app.js`, `werk/scherm.js` en `portaal/portaal.js`: geen schermtoets gezocht.
- Het script `klanten/nieuw-schakelaar.mjs` en de aanroep `--naar-klant` met vaste waarden (`klanten/crm-db.mjs:126-137`).
