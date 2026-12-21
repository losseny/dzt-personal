# NOT-09 Versies bekijken en terugzetten

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke vorige stand van titel en tekst blijft bewaard. De gebruiker ziet de laatste 50 versies en zet er een terug; de huidige tekst wordt daarbij zelf een versie.
- **Stand in v1:** aan (`notities.mjs:312-321`).
- **Wie:** `notitie.schrijven` en de notitie moet zichtbaar zijn (`notities.mjs:313`, `notities.mjs:315`).
- **Schermen:** Command, "Eerdere versies" met bevestiging (`app.js:2225-2231`); portaal zonder bevestiging (`portaal/portaal.js:2321-2325`).
- **Routes, functie of taak:** `POST /api/notities/:id/terug` (`notities.mjs:312-321`); de lijst komt uit `GET /api/notities/:id` (`notities.mjs:111-112`).
- **Regels:** `versie` is een geheel getal; een onbekende versie geeft 404 (`notities.mjs:314`, `notities.mjs:316-317`). Alleen titel en tekst gaan terug; project en privé blijven (`notities.mjs:318`). Audit `notitie.teruggezet` met `naar` en de nieuwe `row_version` (`notities.mjs:319`). `notitie_versie` kan alleen groeien: een trigger weigert wijzigen en wissen (`migraties/020-notities.sql:40`).
- **Gegevens:** leest `notitie_versie`; schrijft `notitie`, `notitie_versie`; `audit_event`.
- **Toets:** `toets.mjs:2290` (kop: "versies").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/notities/:id/terug'`, `bewaar` | `notities.mjs:312`, `notities.mjs:81` |
