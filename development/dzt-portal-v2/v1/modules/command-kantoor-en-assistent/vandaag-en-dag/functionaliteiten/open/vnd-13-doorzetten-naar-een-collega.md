# VND-13 Doorzetten naar een collega

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de klik van de eigenaar wordt een zaak een ticket op naam van een collega. Bij een mailgesprek komt er een doorstuurconcept in Gmail met de link naar het ticket; versturen doet de eigenaar zelf.
- **Stand in v1:** aan. Met de flag van de schrijver van Werk (`SCHRIJVER_VLAG`) aan wordt het een ticket in DZT Service, anders een issue in Linear (`vandaag/doorzet.mjs:99`, `vandaag/doorzet.mjs:109-123`).
- **Wie:** alleen de eigenaar (`cc.eigenaar` en `EIGENAAR`), anders 404 (`vandaag/doorzet.mjs:98`).
- **Schermen:** de knop Doorzetten in Command (`app.js:8095`); het werkwoord "naar" in de chat (module kantoor-motor, `vandaag/doorzet.mjs:5`).
- **Routes, functie of taak:** `POST /api/doorzetten` (`vandaag/doorzet.mjs:97`).
- **Regels:**
  - `aan` moet in `COLLEGAS` uit `kantoor/linear.mjs` staan (`vandaag/doorzet.mjs:101`); titel 1 tot 200 tekens, tekst hooguit 1800 (`vandaag/doorzet.mjs:103-104`).
  - De zaak wordt op de server gekeurd: een mailgesprek dat gewogen is en niet privé; een todo uit de to-do-lijst die niet privé of gevoelig is; een ketenstap in een zakelijke keten; een actiepunt uit een meetingnotitie van hooguit zeven dagen (`vandaag/doorzet.mjs:33-69`).
  - Markering `doorzet:<soort>:<sleutel>-<JJJJMMDD>`: hooguit één ticket per zaak per dag (`vandaag/doorzet.mjs:106`).
  - Na de overstap: de collega moet een actief account hebben (`vandaag/doorzet.mjs:111-112`).
  - Het doorstuurconcept alleen bij een mailgesprek en een nieuw ticket; een fout wordt een zin, geen fout (`vandaag/doorzet.mjs:75-93`, `vandaag/doorzet.mjs:125-126`).
  - Audit `doorzet.ticket` met alleen ids (`vandaag/doorzet.mjs:115`, `vandaag/doorzet.mjs:122`).
- **Gegevens:** leest `mail_threads`, `mail_weging`, `mail_messages`, `notitie`, `gebruiker`; schrijft via `maakTicket` in `werkitem` of via Linear; concept via de routes van DZT Mail.
- **Toets:** `vandaag/toets.mjs:394`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurZaak`, `doorstuur`, `maakDoorzetRoutes` | `vandaag/doorzet.mjs:33`, `vandaag/doorzet.mjs:75`, `vandaag/doorzet.mjs:95` |
