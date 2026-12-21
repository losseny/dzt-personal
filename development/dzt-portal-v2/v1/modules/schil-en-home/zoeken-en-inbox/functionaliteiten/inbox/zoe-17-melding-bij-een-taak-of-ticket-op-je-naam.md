# ZOE-17 Melding bij een taak of ticket op je naam

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie een ticket, item of projecttaak op zijn naam krijgt, krijgt een melding van de soort `taak`. De database doet dit zelf met triggers, zodat elke schrijver meedoet (`migraties/1080-inbox.sql:2-3`).
- **Stand in v1:** aan.
- **Wie:** het systeem; de ontvanger is `toegewezen_aan`.
- **Schermen:** geen scherm (de melding verschijnt in het belletje).
- **Routes, functie of taak:** de triggerfunctie `werkitem_inbox` op `werkitem`, na `INSERT` of `UPDATE OF toegewezen_aan` (`migraties/1080-inbox.sql:38-47`); de triggerfunctie `projectstap_inbox` op `projectstap`, na `INSERT` of `UPDATE OF toegewezen_aan` (trigger `migraties/1080-inbox.sql:58`; geldende functie `migraties/1254-inbox-taak-open.sql:5-12`).
- **Regels:**
  - Werkitem: alleen als er iemand is toegewezen en de status niet `klaar`, `geannuleerd` of `dubbel` is (`migraties/1080-inbox.sql:39`).
  - Werkitem bij aanmaken: alleen als het item in de laatste twee dagen is gemaakt; bij wijzigen: alleen als de toegewezen persoon verandert (`migraties/1080-inbox.sql:40`).
  - Werkitem: de titel is de sleutel met de titel van het item; de app is `service` voor de soort `ticket` en anders `projecten`; het pad is `#<sleutel>` of `#id/<id>`; de sleutel van de regel is `werkitem:<id>:<ontvanger>` (`migraties/1080-inbox.sql:41-43`).
  - Projecttaak: alleen als er iemand is toegewezen en de status niet `klaar` is; bij aanmaken niet als de bron `linear` is; bij wijzigen alleen als de toegewezen persoon verandert (`migraties/1254-inbox-taak-open.sql:6-7`).
  - Projecttaak: de titel is "Taak in <project>: <tekst>"; het pad is `#project/<project>/<taak>`; de sleutel is `projectstap:<id>:<ontvanger>` (`migraties/1254-inbox-taak-open.sql:8-9`).
  - Wie een item terugkrijgt dat hij al eens had, krijgt geen tweede melding: de sleutel is dezelfde (`migraties/1080-inbox.sql:37`).
  - De algemene regels van [ZOE-15](zoe-15-een-melding-maken-inbox-meld.md) gelden: niet aan jezelf, alleen een actief account.
  - Andere triggers die bij Werk horen en ook een melding van de soort `taak` maken (een nieuw ticket in Triage: `migraties/1218-triage-bel.sql:5`, laatst gewijzigd in `migraties/1456-triage-filter.sql:9`) staan in [koppelingen](../../koppelingen.md).
- **Gegevens:** leest `werkitem`, `projectstap`, `project`; schrijft `inbox`.
- **Toets:** `inbox/toets.mjs` (regels 36-38, 58-69, 86-93).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkitem_inbox` en trigger | `migraties/1080-inbox.sql:38-47` |
| `projectstap_inbox` (geldende versie) | `migraties/1254-inbox-taak-open.sql:5-12` |
| Trigger op `projectstap` | `migraties/1080-inbox.sql:58` |
| Bestaande regels naar het nieuwe pad | `migraties/1254-inbox-taak-open.sql:33-38` |
