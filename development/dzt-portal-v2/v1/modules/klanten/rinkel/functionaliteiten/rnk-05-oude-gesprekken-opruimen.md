# RNK-05 Oude gesprekken opruimen

**Module:** [Rinkel](../rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** gesprekken die ouder zijn dan een dag worden gewist. Dat gebeurt bij het volgende inkomende gesprek, niet op een vast tijdstip.
- **Stand in v1:** aan; geen flag (`rinkel/routes.mjs:42`).
- **Wie:** geen gebruiker (onderdeel van RNK-01).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `POST /api/rinkel/<sleutel>` met het veld `from`; de `DELETE` in `ontvang` (`rinkel/routes.mjs:42`). Geen
  achtergrondtaak.
- **Regels:**
  - Het wissen gebeurt bij elk inkomend gesprek met `from` als tekst, ook als de beller daarna niet herkend wordt (`rinkel/routes.mjs:41-45`).
  - Een gebeurtenis van het opnemen ruimt niets op (`rinkel/routes.mjs:32-40`).
  - Grens: `gemaakt < now() - interval '1 day'` (`rinkel/routes.mjs:42`).
- **Gegevens:** schrijft (wist in) `rinkel_gesprek`.
- **Toets:** `rinkel/toets.mjs:67-70`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het opruimen | `rinkel/routes.mjs:42` |
