# SAM-16 De versie onder de inbox met alle release notes

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder de lijst van de inbox staat een knop "Versie <nummer> · Wat is er nieuw". Een klik sluit de inbox en opent hetzelfde venster als SAM-15 met de titel "Wat is er veranderd" en alle notes uit het antwoord.
- **Stand in v1:** aan (`inbox/inbox.js:336-338`, `inbox/inbox.js:346`). `[gecontroleerd]`.
- **Wie:** wie notes krijgt: de knop staat er alleen als er een versie is en de lijst `alle` niet leeg is (`inbox/inbox.js:337`). Buiten de kring is `alle` leeg (`releases/releases.mjs:21`), dus daar staat geen knop, ook al geeft de route de versie wel terug.
- **Schermen:** het inboxpaneel in elke pagina die `inbox.js` laadt (zie SAM-15); niet in de weergave van gesprekken, daar staat een andere knop (`inbox/inbox.js:341-345`).
- **Routes, functie of taak:** `GET /api/releases` (SAM-14); het venster is `toonNieuw` (`inbox/inbox.js:376`).
- **Regels:** het venster toont hooguit de twintig notes van het antwoord (`releases/releases.mjs:27`). Sluiten stuurt ook hier het hoogste getoonde id als gezien (`inbox/inbox.js:398`, `inbox/inbox.js:373`).
- **Gegevens:** leest `release`; schrijft bij sluiten `release_gezien`.
- **Toets:** geen toets op het scherm gevonden; de route in `releases/toets.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De versieknop | `inbox/inbox.js:336-338` |
| `toonNieuw` | `inbox/inbox.js:376` |
