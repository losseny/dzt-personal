# SVC-35 Monitoringmail vastleggen per apparaat

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een monitoringmail (een camera offline, neemt niet op in Milestone, of een melding over het systeem zelf) wordt geen los ticket maar een melding bij het apparaat. Dezelfde melding wordt samengevoegd; na 24 uur stilte begint een nieuwe reeks. Een regel, geen AI.
- **Stand in v1:** achter de flag `werk.storing`, beginwaarde true (`migraties/1135-storingen.sql:38-40`); vastleggen gebeurt in de intake (alleen met stand aan) en in de brug (`werk/support.mjs:204`, `werk/support.mjs:217`, `werk/spiegel.mjs:281`, `werk/spiegel.mjs:294`, `werk/spiegel.mjs:303`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; zie SVC-39.
- **Routes, functie of taak:** `storingUit` (`werk/storing.mjs:44-58`), `monitoringUit` (`werk/storing.mjs:64-71`), `meldingUit` (`werk/storing.mjs:73`), `vastleggen` (`werk/storing.mjs:133-181`).
- **Regels:** herkend worden vier vormen van onderwerpen: Neryx, Continuity, First Mate en de watchtower van Neryx (`werk/storing.mjs:32-36`). Als storing telt alleen offline of "not recording in Milestone"; één deel dat iets anders is, maakt het geheel geen storing (`werk/storing.mjs:37`, `werk/storing.mjs:52-56`). Anders wordt het een systeemmelding op het apparaat met de naam van de locatie (`werk/storing.mjs:60-71`). Eén apparaat per locatie plus IP, of plus naam zonder IP (`werk/storing.mjs:75`). Elke melding één keer per herkomst (`refs`, `werk/storing.mjs:149`). Dezelfde storing van een tweede bron binnen 3 minuten komt op dezelfde regel, met hooguit 20 herkomsten (`werk/storing.mjs:26`, `werk/storing.mjs:150-156`); een systeemmelding wordt nooit samengevoegd (`werk/storing.mjs:150-151`). Na 24 uur stilte een nieuwe reeks; een open ticket van de vorige reeks krijgt daar een regel over (`werk/storing.mjs:161-170`). Binnen een reeks komt een nieuwe melding in het werklog van het open ticket (`werk/storing.mjs:171-177`).
- **Gegevens:** schrijft `apparaat`, `apparaat_melding`, `werkbericht`, `werkitem` (`gewijzigd`).
- **Toets:** `werk/toets-storing.mjs` (herkennen, samenvoegen, één keer per issue).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `storingUit`, `monitoringUit`, `meldingUit`, `sleutelVan` | `werk/storing.mjs:44`, `werk/storing.mjs:64`, `werk/storing.mjs:73`, `werk/storing.mjs:75` |
| `vastleggen`, `SAMEN_MIN`, `STIL_UUR` | `werk/storing.mjs:133`, `werk/storing.mjs:26` |
