# Kantoor-hulp: offline en toestellen

**Module:** [Kantoor-hulp](kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Feedback:** Command zet alles onder `/api/feedback` in `NIET_LOKAAL`: meldingen en check-ins zijn altijd vers en staan niet in de kopie op het toestel (`app.js:5093`). `[gecontroleerd]`
- **Dubbele tik of wachtrij:** de schil stuurt per melding een nieuwe `uuid` mee (`dzt-schil.js:739-740`); dezelfde `uuid` nog eens maakt aan de serverkant niets nieuws (`kantoor/feedback.mjs:248-249`). De knop van de Uren-app stuurt geen `uuid`; de server maakt er per verzoek een (`kantoor/feedback.mjs:199`). Of de servicewerker of de wachtrij van de Uren-app dit verzoek laat wachten, is niet nagelezen `[onbekend]`.
- **Dossier, offerte binnen, prijsaanvraag en dashboardkeuze:** geen eigen offline gedrag gevonden in de gelezen code.
