# KTM-03 De briefing van Chief

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bovenaan het paneel van Chief staat één zin over wat voorgaat, hooguit drie kaarten met knoppen, per collega hoeveel er daarna kan en per collega hoeveel voorstellen op een ja wachten.
- **Stand in v1:** aan; geen model (`kantoor/kern.mjs:382`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** `briefing` in het scherm Kantoor (`app.js:10406-10430`); knoppen per kaart `kaartKnoppen` (`app.js:10390-10404`).
- **Routes, functie of taak:** `GET /api/kantoor`, velden `briefing` en `opJou` (`kantoor/routes.mjs:480-488`); `chefBriefing` (`kantoor/kern.mjs:383-397`).
- **Regels:** de eerste drie meldingen van Chief zijn de kaarten (`kantoor/kern.mjs:384`). De zin telt alleen wat echt `voor` heet (`kantoor/kern.mjs:389-395`). "Kan daarna" telt per collega de meldingen die niet `wacht` zijn en niet al getoond (`kantoor/kern.mjs:386-388`). "Wacht op jouw ja": voorstellen van de laatste zeven dagen zonder ja of nee, hooguit 40, zonder concepten die al in DZT Mail staan (`kantoor/routes.mjs:481-485`). Knoppen bij een mailvraag: Zet antwoord klaar (KTM-09), Pak op (een keten in Notion, module Regels en ketens), Open, Praat met en Klaar in DZT Mail (`app.js:10391-10400`).
- **Gegevens:** leest `kantoor_bericht`, `mail_drafts`.
- **Toets:** `kantoor/toets.mjs:564` (de briefing als scherm), `kantoor/toets.mjs:990` (wat op ja wacht).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `chefBriefing`, `TELWOORD`, `opJou`, `briefing`, `kaartKnoppen` | `kantoor/kern.mjs:383`, `kantoor/kern.mjs:380`, `kantoor/routes.mjs:484`, `app.js:10406`, `app.js:10390` |
