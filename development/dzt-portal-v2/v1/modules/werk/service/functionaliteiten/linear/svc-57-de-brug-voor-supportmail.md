# SVC-57 De brug voor supportmail

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zolang de supportmail nog in de intake van Linear-team Service binnenkomt, wordt elk SER-issue dat na de overstap ontstond één keer een ticket in Triage. Storingen, Care-meldingen en ruis worden geen ticket.
- **Stand in v1:** achter `werk.brug`, beginwaarde true (`migraties/1510-werk-brug.sql:4-6`); stopt zodra `werk.intake` aan staat (`werk/spiegel.mjs:273`); alleen na de overstap (de spiegelronde roept hem dan aan, `werk/spiegel.mjs:340-342`). `CLAUDE.md:2550` zegt dat hij in productie uit staat `[alleen documentatie]`. `[gecontroleerd]` voor de code.
- **Wie:** geen gebruiker.
- **Schermen:** geen; de tickets staan in Tickets, de ruis in Overig op support.
- **Routes, functie of taak:** `brugRonde` (`werk/spiegel.mjs:271-328`), in de taak `werk-spiegel`.
- **Regels:** zonder `overstap_op` niets (`werk/spiegel.mjs:276-277`). Elke ronde alle SER-issues sinds de overstap, hooguit 10 pagina's (`werk/spiegel.mjs:267-270`, `werk/spiegel.mjs:283-326`). Een storing wordt een melding bij het apparaat (`werk/spiegel.mjs:294`, `werk/spiegel.mjs:303`). Een Care-melding gaat één keer naar de licentielijst (`werk/spiegel.mjs:299-301`). Ruis van de laatste week wordt een regel in `werk_ruis` met het Linear-id (`werk/spiegel.mjs:302-311`). De rest: één ticket via `maakTicket` met bron `intake`, het Linear-id als `bron_ref` en `linear_id`, de Linear-sleutel bovenaan de omschrijving en niet in `werk_alias` (`werk/spiegel.mjs:257-265`, `werk/spiegel.mjs:314-321`). Daarna wordt het nooit meer bijgewerkt (`werk/spiegel.mjs:262`). Elk issue in een eigen transactie (`werk/spiegel.mjs:289-323`).
- **Gegevens:** schrijft `werkitem`, `werk_ruis`, `apparaat`, `apparaat_melding`, `werkbijlage`; leest `werk_spiegel`.
- **Toets:** `werk/toets-a.mjs` (brug stopt).
- **Zekerheid:** `[gecontroleerd]`; `careMeldingVastleggen` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `brugRonde`, `BRUG` | `werk/spiegel.mjs:271`, `werk/spiegel.mjs:267` |
