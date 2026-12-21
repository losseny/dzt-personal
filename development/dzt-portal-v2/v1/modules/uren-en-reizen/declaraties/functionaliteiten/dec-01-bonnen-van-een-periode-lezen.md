# DEC-01 Bonnen van een periode lezen

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de bonnen van één persoon tussen twee datums, met per bon of er een bestand is, of hij aan Amex hangt, de export, de rit, of het een concept is en de stand van het akkoord.
- **Stand in v1:** aan; geen flag (`declaraties.mjs:74-81`).
- **Wie:** de eigen bonnen met `decl.eigen`; die van een ander met `rit.overzicht` (`declaraties.mjs:78`).
- **Schermen:** Mijn uren in Command (`app.js:672`); het ritvenster in Command, alleen parkeerbonnen van die week (`app.js:1830`); Mijn week in de Uren-app (`urenapp/urenapp.js:302`). Zie DEC-10 en DEC-12.
- **Routes, functie of taak:** `GET /api/declaraties?van=&tot=&gebruiker=` (`declaraties.mjs:74`).
- **Regels:**
  - `van` en `tot` zijn geldige datums en `van` ligt niet na `tot` (`declaraties.mjs:76`).
  - Zonder `gebruiker` gaat het om de ingelogde persoon (`declaraties.mjs:75`).
  - Het bonbestand zelf gaat niet mee, alleen `heeft_bon`; ook `amex_gekoppeld` is alleen ja of nee (`declaraties.mjs:79-80`).
  - Gesorteerd op datum en id (`declaraties.mjs:80`).
  - Afgewezen bonnen en concepten staan er gewoon tussen; het scherm toont de stand (`app.js:1902-1903`).
- **Gegevens:** leest `declaratie`.
- **Toets:** `toets.mjs:2161-2162` (eigen lijst met `heeft_bon` en `amex_gekoppeld`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/declaraties` | `declaraties.mjs:74-81` |
| Laden in Mijn uren | `app.js:672` |
| Laden in de Uren-app | `urenapp/urenapp.js:302` |
