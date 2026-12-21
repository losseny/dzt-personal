# KNS-06 Kanban: de fase wijzigen door te slepen

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kansen als kaarten in een baan per fase, met per baan het aantal en de som van de waarde; een kaart slepen of de pijltjes gebruiken wijzigt de fase.
- **Stand in v1:** aan (achter `salesapp`). `[gecontroleerd]`.
- **Wie:** lezen zie KNS-01; slepen en pijltjes alleen bij `schrijven` (de eigenaar) (`salesapp/salesapp.js:221`, `salesapp/salesapp.js:224`, `salesapp/salesapp.js:229`).
- **Schermen:** DZT Sales › Kanban (`salesapp/salesapp.js:215-235`).
- **Routes, functie of taak:** `POST /api/salesappdeal` met `veld: status` (KNS-05).
- **Regels:** er zijn vijf banen: Lead tot en met Closed; Lost heeft geen baan (`salesapp/salesapp.js:234`). De pijl terug ontbreekt in de eerste baan, de pijl vooruit bij Closed (`salesapp/salesapp.js:230-231`). Slepen naar dezelfde fase doet niets (`salesapp/salesapp.js:222`).
- **Gegevens:** zie KNS-05.
- **Toets:** geen toets gevonden voor het scherm; de schrijfroute zie KNS-05.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kanbanBlok` | `salesapp/salesapp.js:215` |
