# URN-44 Hulp, feedback en links naar andere schillen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een uitlegvenster (de vraagtekenknop), een knop Feedback geven en links Naar Command en Naar Learning.
- **Stand in v1:** aan; geen flag in de gelezen regels (`urenapp/urenapp.js:676-679`, `urenapp/urenapp.js:1607-1617`). `[gecontroleerd]`.
- **Wie:** iedere gebruiker van de Uren-app; Naar Command op een eigen host alleen als `ik.command` gezet is (`urenapp/urenapp.js:21-25`); Naar Learning alleen op de host `uren.` voor wie Learning heeft (`urenapp/urenapp.js:28-31`).
- **Schermen:** Uren-app (`hulpVenster` op `urenapp/urenapp.js:676-679`, `feedbackKnop` op `urenapp/urenapp.js:1607-1617`).
- **Routes, functie of taak:** `POST /api/feedback` (module Kantoor, `urenapp/urenapp.js:1613`).
- **Regels:** op het portaal staat de feedbackknop niet in de app zelf (`urenapp/urenapp.js:1608`). De uitleg verwijst naar de handleiding in Learning (`urenapp/urenapp.js:666`, `urenapp/urenapp.js:674`).
- **Gegevens:** geen eigen tabellen.
- **Toets:** `urenapp/toets.mjs:396`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `hulpVenster`, `feedbackKnop`, `naarCommand`, `naarLearning` | `urenapp/urenapp.js:676`, `urenapp/urenapp.js:1607`, `urenapp/urenapp.js:21`, `urenapp/urenapp.js:28` |
