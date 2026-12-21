# KPO-29 Een klantcontact overal afmelden

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar haalt alle sessies en bekende toestellen van één klantaccount weg. Wachtwoord, code-app en toegang blijven; bij de volgende aanmelding vraagt het portaal weer de code.
- **Stand in v1:** aan; geen flag in de route.
- **Wie:** alleen de eigenaar (`klantportaal/routes.mjs:711`).
- **Schermen:** Command, klantkaart, knop Overal afmelden, alleen bij een ingestelde login (`app.js:9200-9203`).
- **Routes, functie of taak:** `POST /api/klanttoegang/:id/afmelden` (`klantportaal/routes.mjs:710-716`).
- **Regels:** alleen een account met rol `klant` (`klantportaal/routes.mjs:712`). Wist `sessie` en `klant_toestel` van dat account en geeft de aantallen terug (`klantportaal/routes.mjs:713-715`). Audit `klantlogin.afgemeld` met de aantallen (`klantportaal/routes.mjs:714`).
- **Gegevens:** schrijft `sessie`, `klant_toestel`, `audit_event`.
- **Toets:** `klantportaal/toets-klantmail.mjs:260`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanttoegang/:id/afmelden'` | `klantportaal/routes.mjs:710` |
