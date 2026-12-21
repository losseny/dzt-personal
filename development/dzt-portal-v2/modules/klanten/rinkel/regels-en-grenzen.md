# Rinkel: regels en grenzen

**Module:** [Rinkel](rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Twee sloten op de webhook.** Rinkel tekent zijn verzoeken niet (`rinkel/routes.mjs:6-7`). Daarom een geheime sleutel in het adres,
  waarvan alleen de hash in de database staat. Als tweede slot gelden de afzenderadressen in `RINKEL_IPS` via de kop `cf-connecting-ip`
  (`rinkel/routes.mjs:13`, `rinkel/routes.mjs:23-26`). Zonder die kop wordt geweigerd (`rinkel/routes.mjs:24-25`).
- **Niet herkenbaar zonder sleutel.** Zonder geldige sleutel valt het verzoek door naar de rest van de server, volgens het commentaar met
  hetzelfde antwoord als een route die niet bestaat (`server.mjs:1445-1447`).
- **Vóór de identiteit, geen bon, geen audit** (`server.mjs:1445-1446`). Er wordt geen audit-actie geschreven door deze module
  (`rinkel/routes.mjs:1-50`).
- **Eerst antwoorden, dan verwerken.** `200` gaat terug voordat de gebeurtenis verwerkt is; een fout komt alleen in het log
  (`server.mjs:1449-1450`).
- **Privacy: geen nummer.** Het nummer van de beller wordt niet bewaard of gelogd (`rinkel/routes.mjs:6`, `migraties/1082-rinkel.sql:3`); ook
  niet van een onbekende beller (`rinkel/routes.mjs:45`). De logregels van de module zijn `vreemd_ip` met het afzenderadres, `geen_ip` en de
  foutcode (`rinkel/routes.mjs:25`, `server.mjs:1450`). Het script toont geen nummers (`scripts/rinkel.mjs:2`).
- **Alleen bij precies één klant.** Twijfel geeft niets (`rinkel/kern.mjs:14-15`, `rinkel/kern.mjs:29`).
- **Alleen voor wie opneemt.** De regel gaat naar één persoon, die van `answeredBy` (`rinkel/routes.mjs:35-38`).
- **Idempotent.** Een gesprek staat één keer in `rinkel_gesprek` (`rinkel/routes.mjs:46`); een regel staat één keer per persoon per gesprek in
  `inbox` (`migraties/1080-inbox.sql:16`, `migraties/1080-inbox.sql:29`). Rinkel kan dezelfde gebeurtenis opnieuw sturen zonder tweede regel
  (`rinkel/toets.mjs:56-58`).
- **Kort bewaren.** Een gesprek wordt na een dag gewist bij het volgende inkomende gesprek (`rinkel/routes.mjs:42`; zie RNK-05).
- **De app maakt geen sleutels.** De rol `dzt_uren` mag `rinkel_sleutel` alleen lezen (`migraties/1082-rinkel.sql:21-22`).
- **Een regel, geen AI** (`rinkel/routes.mjs:6`, `migraties/1082-rinkel.sql:1`).
