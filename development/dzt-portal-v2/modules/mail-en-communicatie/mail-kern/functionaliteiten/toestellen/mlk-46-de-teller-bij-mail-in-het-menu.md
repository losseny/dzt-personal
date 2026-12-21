# MLK-46 De teller bij Mail in het menu

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het menu van het portaal staat bij Mail het aantal ongelezen gesprekken in Gevraagd aan mij van de eerste eigen mailbox.
- **Stand in v1:** aan voor wie het Command-menu ziet (`dzt-schil.js:680`, `dzt-schil.js:718`). `[gecontroleerd]`.
- **Wie:** alleen als `command` waar is (`dzt-schil.js:707`, `dzt-schil.js:718`); het commentaar noemt de eigenaar (`dzt-schil.js:703`).
- **Schermen:** het menu van de schil (`dzt-schil.js:680`, `dzt-schil.js:917`).
- **Routes, functie of taak:** `telMail` met `GET /api/v1/mailboxes` en `GET /api/v1/inbox?filter=aanmij&mailboxId=` (`dzt-schil.js:706-712`).
- **Regels:** elke minuut zolang het venster zichtbaar is (`dzt-schil.js:707`, `dzt-schil.js:718`). Alleen mailboxen met rol `editor` die geen support zijn; de eerste telt (`dzt-schil.js:709-710`). Het getal is `filteredUnread` (`dzt-schil.js:710`). Een fout laat de teller staan (`dzt-schil.js:712`).
- **Gegevens:** via de routes.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `telMail`, `mailTeller` | `dzt-schil.js:706`, `dzt-schil.js:705` |
