# SRV-25 Routes samenvoegen en in het proces aanroepen

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `maakServer` bouwt één routetabel uit de eigen routes van `server.mjs` en de routes die elke module aanlevert. Dezelfde tabel wordt ook binnen het proces aangeroepen, zonder HTTP, door andere modules en door achtergrondtaken.
- **Stand in v1:** aan.
- **Wie:** het proces zelf; een interne aanroep krijgt een `ik` mee en de route toetst daarop zijn rechten.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakServer({...})` (`server.mjs:459`); het object `routes` (`server.mjs:653-1081`); de haken op het serverobject (`server.mjs:1663-1690`).
- **Regels:**
  - `routes` bevat 21 eigen routes van `server.mjs` (`inventaris/routes/hoofdmap.md`) en 108 regels die met `...` de routes van een module invoegen (telling van regels die op het niveau van de tabel met `...` beginnen, `server.mjs:653-1081`). Staat een sleutel twee keer, dan wint de laatste; of dat voorkomt is niet nagegaan `[onbekend]`.
  - `maakServer` krijgt alle diensten van buiten als parameter (database, identiteit, Google-login, PDF-makers, Notion, agenda, Gmail, Linear, push, modellen); de toetsen geven nepdiensten mee (`server.mjs:459`, `toets.mjs:163`).
  - Modules krijgen een functie `intern(sleutel, ctx)` die `routes[sleutel](ctx)` aanroept, in twee vormen: met en zonder `c: db` (`server.mjs:605`, `server.mjs:638`, `server.mjs:938`, `server.mjs:947`, `server.mjs:1049`).
  - `roep(ik)(pad)` leest een GET-route in het proces voor Open; een fout wordt `null` met alleen pad en code in het log (`server.mjs:608-614`).
  - Onder `UREN_PG` worden de lezers van het Kantoor niet gezet (`server.mjs:633`).
  - Op het serverobject staan haken voor het opstartblok: `urenKlanten`, `mutatiesBezig`, `voorladen`, `tips`, `bundel`, `kantoor`, `stemNu`, `voorbereiding`, `offerteKoppeling` (`server.mjs:1674-1690`). Ze roepen routes aan als de eigenaar via `gebruiker({ email: EIGENAAR, lokaal: true })` (`server.mjs:1678-1686`).
  - De briefing en de agenda van de assistent krijgen `gebruiker` en een functie die een route in het proces leest (`server.mjs:1667-1670`).
  - `server.mjs` exporteert zelf opnieuw `Fout`, `eis`, `isDatum`, `isId`, `tekst`, `mag`, `audit` uit `hulp.mjs` (`server.mjs:221`).
  - In `server.voorbereiding` staat een lijst van woorden die niet in een zoekvraag mogen (`server.mjs:1689`; namen niet overgenomen).
- **Gegevens:** `open_kern` (laden, bewaren en na 30 dagen wissen van de kern voor Open, `server.mjs:621-623`; de functionaliteit hoort bij module vandaag-en-dag).
- **Toets:** `toets.mjs:163` bouwt de server; elke moduletoets doet hetzelfde met eigen nepdiensten.
- **Zekerheid:** `[gecontroleerd]` voor de opbouw. De regels `server.mjs:940-1081` zijn gelezen tot 230 tekens per regel; wat daarachter op een regel staat is commentaar of extra parameters en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakServer` | `server.mjs:459` |
| `routes` | `server.mjs:653` |
| `roep` | `server.mjs:608` |
| Haken op het serverobject | `server.mjs:1674-1690` |
| Imports van alle modules | `server.mjs:14-219` |
