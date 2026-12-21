# SVC-42 De escalatieronde

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke vijf minuten krijgt een ticket dat te lang zonder eigenaar staat, een belletje en een push: na 1 werkuur de verantwoordelijke van de week, na 2 werkuren het team, na 4 werkuren de verantwoordelijke en de eigenaar; elk vol werkuur opnieuw tot iemand hem oppakt. Tickets van de securitybot krijgen één belletje per dag.
- **Stand in v1:** `support.escalatie` begint false en de schaduw true (`migraties/1390-support-escalatie.sql:44-47`); migratie 1431 zet de escalatie aan en de schaduw uit (`migraties/1431-escalatie-mail.sql:8-9`). Alleen tickets vanaf 14 december 2026 (`werk/escalatie.mjs:29`, `werk/escalatie.mjs:122`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde.
- **Schermen:** geen; de uitkomst staat in het belletje en in de cijfers van SVC-41.
- **Routes, functie of taak:** taak `support-escalatie`, elke `5 * 60e3` ms (`server.mjs:2147-2154`); `escalatieRonde` (`werk/escalatie.mjs:119-180`); de schakelaar `werk/escalatie-schakelaar.mjs`.
- **Regels:** de klok telt werkminuten: werkdagen 08:00-18:00 zonder feestdagen; bij een lopend contract waarvan de omschrijving Paraat of All-in noemt elke dag 08:00-20:00, hooguit 30 dagen terug (`werk/escalatie.mjs:40-42`, `werk/escalatie.mjs:56-70`). Trappen na 60, 120 en 240 minuten, bij Paraat en All-in de helft (`werk/escalatie.mjs:35`, `werk/escalatie.mjs:73`). Trap 1 en 3 gaan naar de verantwoordelijke (zonder rooster het team); trap 3 ook naar de eigenaar; trap 2 naar het team: wie in de laatste 8 weken dienst had plus de vervanger van deze week, anders iedereen met `werk.gebruiken`, zonder de eigenaar (`werk/escalatie.mjs:124-133`, `werk/escalatie.mjs:151`). Elke trap één keer per ticket; trap 3 komt terug na een vol werkuur (`werk/escalatie.mjs:143-150`, `werk/escalatie.mjs:152-154`). In de schaduw alleen vastleggen (`werk/escalatie.mjs:156`). Belletje via `inbox_meld` soort `escalatie` (`werk/escalatie.mjs:158-161`). Push: niet in de stille uren, hooguit één per uur per ticket, vlak ervoor opnieuw gekeken of het ticket nog van niemand is (`werk/escalatie.mjs:173-177`); vaste tekst met alleen de sleutel (`werk/escalatie.mjs:94`). Tickets met bron `beveiliging`: één belletje per dag voor de verantwoordelijke (`werk/escalatie.mjs:134-142`). Nooit een status of prioriteit (`werk/escalatie.mjs:9`).
- **Gegevens:** schrijft `support_escalatie`, `inbox`, `push_toestel` (`verlopen`, `laatst_ok`); leest `werkitem`, `support_dienst`, `gebruiker`, `rol_permissie`, `care_contract`.
- **Toets:** `werk/toets-escalatie.mjs`; de zelftoets van `werk/escalatie.mjs` (`werk/escalatie.mjs:256-280`).
- **Zekerheid:** `[gecontroleerd]`; `stuurPush`, `stilUur` en `feestdag` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `escalatieRonde`, `werkMinuten`, `trapVoor`, `pushAan` | `werk/escalatie.mjs:119`, `werk/escalatie.mjs:56`, `werk/escalatie.mjs:73`, `werk/escalatie.mjs:90` |
| `TELT_SQL`, `KORT_SQL`, `OPEN`, `VANAF`, `GRENS` | `werk/escalatie.mjs:34`, `werk/escalatie.mjs:41`, `werk/escalatie.mjs:39`, `werk/escalatie.mjs:29`, `werk/escalatie.mjs:35` |
| taak | `server.mjs:2147` |
