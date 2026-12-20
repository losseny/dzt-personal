# SCH-14 Tellers bij Mail en Chat in het menu

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** achter Mail staat het aantal ongelezen gesprekken in Gevraagd aan mij; achter Chat het aantal ongelezen berichten over alle gesprekken.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** Mail: alleen wie `command` heeft in `/api/ik` (`dzt-schil.js:707`, `dzt-schil.js:718`). Chat: alleen wie `teambord` heeft in `/api/ik` (`dzt-schil.js:722`, `dzt-schil.js:728`).
- **Schermen:** het portaalmenu (SCH-11).
- **Routes, functie of taak:** `GET /api/v1/mailboxes` en `GET /api/v1/inbox?filter=aanmij&mailboxId=<id>` (`dzt-schil.js:709-710`; module mail); `GET /api/chat` (`dzt-schil.js:724`; module chat). `telMail` (`dzt-schil.js:706-713`), `telChat` (`dzt-schil.js:721-727`).
- **Regels:** beide tellen bij het laden en daarna elke 60000 ms, alleen zolang het venster zichtbaar is (`dzt-schil.js:707`, `dzt-schil.js:718`, `dzt-schil.js:722`, `dzt-schil.js:728`). Mail neemt de eerste postbus met de rol `editor` die geen supportbus is en leest `counts.filteredUnread` (`dzt-schil.js:709-710`). Een hash die met `#chat` begint telt de chat na 1500 ms opnieuw (`dzt-schil.js:729`). Een gewijzigde teller geeft het event `dzt-mailteller`, waarop het menu opnieuw tekent (`dzt-schil.js:711`, `dzt-schil.js:725`, `dzt-schil.js:932`). Boven 99 staat er `99+` (`dzt-schil.js:918`). Een fout laat de teller staan (`dzt-schil.js:712`, `dzt-schil.js:726`).
- **Gegevens:** geen eigen gegevens.
- **Toets:** geen toets gevonden (gezocht op `dzt-mailteller` in de toetsbestanden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `telMail` | `dzt-schil.js:706` |
| `telChat` | `dzt-schil.js:721` |
| de teller in de link | `dzt-schil.js:917-918` |
