# MLN-20 Inplannen op zijn klik: een voorstel

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een zaak (een gesprek, een todo, een ketenstap of een leerstuk) vraagt de gebruiker een voorstel voor een werkblok: het eerste vrije slot plus tot drie momenten voor Ander moment; daarbij de dagen die dicht zijn.
- **Stand in v1:** aan; geen beleid nodig: zijn klik is het bevel (`mail/planblok.mjs:436-440`, `mail/routes.mjs:662-663`). `[gecontroleerd]`.
- **Wie:** een actieve gebruiker (`mail/planblok.mjs:457-461`); bij een gesprek alleen als editor van de mailbox (`mail/planblok.mjs:462-468`).
- **Schermen:** de werklijst, Inplannen (route en scherm in mail-kern, MLK-40); Groei voor een leerstuk via `maakLerenRoutes` (`server.mjs:1010`).
- **Routes, functie of taak:** `GET /api/v1/werkblok?thread=&todo=&stap=&duur=&gmail=` (`mail/routes.mjs:662-663`); `werkblokVoorstel` (`mail/planblok.mjs:474-492`); ook vanuit de taak `reiskosten` (`server.mjs:1927-1928`).
- **Regels:**
  - Een zaak is een gesprek-, todo- of stap-id in de vorm van een uuid, of een leerstuk met een getal; anders 400 (`mail/planblok.mjs:441-447`).
  - Een todo of stap met een Gmail-gesprek-id van deze gebruiker telt als dat gesprek (`mail/planblok.mjs:449-456`).
  - Duur: 15, 30, 60, 120 of 240 minuten als gevraagd; anders de schatting van het Doen-item; anders 30 minuten (`mail/planblok.mjs:441`, `mail/planblok.mjs:477`).
  - Een gesprek met een vrij schaduwslot krijgt dat slot voorop (`mail/planblok.mjs:483-489`).
  - Agenda niet volledig gelezen: `agenda_onbekend`; geen plek: `geen_plek` (`mail/planblok.mjs:479`, `mail/planblok.mjs:491`). Dichte dagen met hun code, behalve vrij (`mail/planblok.mjs:481`).
- **Gegevens:** leest `app_users`, `gebruiker`, `mail_threads`, `mailbox_grants`, `mail_werkitem`, `mail_actie` en de agenda.
- **Toets:** `mail/toets.mjs:2531-2584`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkblokVoorstel`, `zaakVan`, `metGesprek` | `mail/planblok.mjs:474`, `mail/planblok.mjs:442`, `mail/planblok.mjs:451` |
| De route | `mail/routes.mjs:662` |
