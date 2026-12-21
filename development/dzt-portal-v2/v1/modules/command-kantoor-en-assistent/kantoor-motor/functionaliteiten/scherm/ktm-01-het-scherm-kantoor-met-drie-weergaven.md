# KTM-01 Het scherm Kantoor met drie weergaven

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet het AI-team: Chief, de Board en zeven medewerkers, elk met een bureau, een gesprek, rechten en lessen. Hij kiest de weergave Chief (alleen het paneel van Chief), Tafel (alle medewerkers) of Groep (één groepschat).
- **Stand in v1:** aan op `app.` en op `/command`; op het portaal doorgestuurd: `#kantoor` gaat daar naar `/#concepten` (`app.js:111`, `app.js:121`, `app.js:389-390`). De keuze van de weergave staat op het toestel in `localStorage` onder `kantoor-weergave` (`app.js:10341`, `app.js:10594`). `[gecontroleerd]`
- **Wie:** alleen de eigenaar: recht `cc.eigenaar` en het e-mailadres van de eigenaar (`kantoor/routes.mjs:51`, `kantoor/routes.mjs:334`).
- **Schermen:** `#kantoor` in Command (`toonKantoor`, `app.js:10340-10622`; menu `app.js:543`; `SCHERMEN` `app.js:368`). Chief rechtsonder valt weg op dit scherm (`app.js:392`).
- **Routes, functie of taak:** `GET /api/kantoor` zonder parameters (`kantoor/routes.mjs:452-492`): bureaus, briefing, afgewezen, gehaald, gesprekken (hooguit `TOON` = 40 berichten per gesprek plus open voorstellen van de laatste zeven dagen, `kantoor/routes.mjs:26`, `kantoor/routes.mjs:454-456`), bezig, trechter, teller, rechten, lessen, `opJou`, `actieStanden`, `acties`, `velden` en `meting`.
- **Regels:** het scherm herlaadt elke 15 s maar tekent alleen bij verschil (`app.js:10348-10349`); zolang iemand nadenkt elke halve seconde `?alleen=schrijft` (`app.js:10370-10388`, zie KTM-13). Een concept-voorstel waarvan het concept al in DZT Mail staat heet `conceptKlaar` (`kantoor/routes.mjs:474-479`).
- **Gegevens:** leest `kantoor_bericht`, `kantoor_open`, `kantoor_teller`, `kantoor_recht`, `kantoor_les`, `kantoor_afgewezen`, `mail_drafts` en via de bronnen meer (zie KTM-02).
- **Toets:** `kantoor/toets.mjs:80` (toegang), `kantoor/toets.mjs:95` (bronnen).
- **Zekerheid:** `[gecontroleerd]`; het scherm zelf is niet in een browser bekeken.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/kantoor'`, `alleenEigenaar`, `toonKantoor`, `portaalPlek` | `kantoor/routes.mjs:333`, `kantoor/routes.mjs:51`, `app.js:10340`, `app.js:116` |
