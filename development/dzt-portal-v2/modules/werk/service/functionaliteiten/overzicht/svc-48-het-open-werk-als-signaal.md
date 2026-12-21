# SVC-48 Het open werk als signaal voor andere schermen

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één bron voor het open werk van het team (tickets, dev en projecttaken) met regels voor stil, over de datum, per persoon en de radar (hooguit twee regels over werk van een collega dat nu aandacht vraagt). Service gebruikt het in Wie doet wat; andere modules op Je dag, het teambord, Wie is waar en de HR-cijfers.
- **Stand in v1:** aan; geen scherm in deze module. `[gecontroleerd]`.
- **Wie:** de aanroeper beslist.
- **Schermen:** geen hier; zie [koppelingen](../../koppelingen.md).
- **Routes, functie of taak:** `leesOpenWerk` (`werk/signalen.mjs:16-31`), `isOver`, `isStil` (`werk/signalen.mjs:34-35`), `perPersoon` (`werk/signalen.mjs:38-47`), `radar` (`werk/signalen.mjs:54-62`), `werkHref` (`werk/signalen.mjs:65`).
- **Regels:** stil = kalenderdagen in Nederland sinds de laatste beweging; bij een ticket aangemaakt, de Linear-tijd of het laatste bericht; bij een projecttaak de laatste wijziging of opmerking (`werk/signalen.mjs:13`, `werk/signalen.mjs:19`, `werk/signalen.mjs:26`). Projecttaken alleen van projecten die niet afgerond en niet on hold zijn (`werk/signalen.mjs:29`). Backlog telt niet als lopend werk (`werk/signalen.mjs:33`). Grenzen: stil vanaf 7 dagen, de radar vanaf 3 dagen bezig zonder beweging, hooguit 2 regels, nooit van jezelf (`werk/signalen.mjs:8-10`, `werk/signalen.mjs:54-62`).
- **Gegevens:** leest `werkitem`, `werkbericht`, `projectstap`, `projectstap_opmerking`, `project`, `klant`, `gebruiker`, `care_contract`.
- **Toets:** de zelftoets van `werk/signalen.mjs` in de keten (`werk/signalen.mjs:67-90`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesOpenWerk`, `perPersoon`, `radar`, `werkHref` | `werk/signalen.mjs:16`, `werk/signalen.mjs:38`, `werk/signalen.mjs:54`, `werk/signalen.mjs:65` |
| `STIL_DAGEN`, `RADAR_STIL`, `RADAR_MAX` | `werk/signalen.mjs:8-10` |
