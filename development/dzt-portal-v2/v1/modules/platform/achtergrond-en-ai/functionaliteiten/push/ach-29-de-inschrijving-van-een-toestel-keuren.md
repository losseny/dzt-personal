# ACH-29 De inschrijving van een toestel keuren

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voordat een route een toestel voor meldingen opslaat, keurt deze functie de inschrijving die de browser stuurt: het adres van de pushdienst en de twee sleutels.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker rechtstreeks; de routes van andere modules die een toestel aanmelden.
- **Schermen:** geen scherm in deze module.
- **Routes, functie of taak:** geen eigen route; `keurInschrijving(b)` (`push.mjs:88-97`). Aanroepen: `mail/routes.mjs:639`, `learning/routes.mjs:389`, `urenapp/routes.mjs:449`.
- **Regels:**
  - Het endpoint is een tekst van hooguit 1000 tekens en een `https`-adres (`push.mjs:89-90`).
  - De host staat in `PUSHDIENSTEN` (vier hosts) of eindigt op `.notify.windows.com` (`push.mjs:15`, `push.mjs:91`).
  - `p256dh` is base64 en 65 bytes; `auth` is base64 en 16 bytes (`push.mjs:92-94`).
  - De naam van het toestel wordt ingekort tot 60 tekens; zonder naam `toestel` (`push.mjs:95`).
  - Het antwoord is `{ fout }` met een tekst of `{ endpoint, p256dh, auth, naam }` (`push.mjs:90-96`).
- **Gegevens:** geen tabel in deze functie; de aanroeper schrijft `push_toestel`.
- **Toets:** `mail/toets.mjs:1032-1036`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurInschrijving`, `PUSHDIENSTEN` | `push.mjs:88`, `push.mjs:15` |
| De routes die een toestel opslaan | `mail/routes.mjs:636-650`, `learning/routes.mjs:389`, `urenapp/routes.mjs:449` |
