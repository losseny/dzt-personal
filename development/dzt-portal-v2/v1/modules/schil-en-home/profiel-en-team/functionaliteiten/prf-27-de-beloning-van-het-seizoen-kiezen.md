# PRF-27 De beloning van het seizoen kiezen

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar vult in wat nummer één van het lopende seizoen wint. Iedereen ziet die tekst bij de ranglijst.
- **Stand in v1:** aan; geen flag (`seizoen/routes.mjs:62-70`). `[gecontroleerd]`.
- **Wie:** alleen het account waarvan de e-mail gelijk is aan `EIGENAAR`; anders 403 (`seizoen/routes.mjs:65`).
- **Schermen:** Werk, `#seizoen`: een invoerveld met Opslaan als `magBeloning` waar is, anders alleen de tekst (`werk/scherm.js:4821-4825`).
- **Routes, functie of taak:** `POST /api/seizoen` met `{ beloning }` (`seizoen/routes.mjs:62-70`). Dezelfde route dient PRF-28.
- **Regels:** De tekst is hooguit 300 tekens; leeg wordt `null` (`seizoen/routes.mjs:66-67`). De rij van het lopende kwartaal wordt aangemaakt of overschreven (`seizoen/routes.mjs:68`). De route schrijft geen audit (`seizoen/routes.mjs:64-70`) en staat in `ZONDER_BON` (`server.mjs:1116`).
- **Gegevens:** schrijft `seizoen`.
- **Toets:** `seizoen/toets.mjs:90`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de tak `beloning` | `seizoen/routes.mjs:64` |
| het formulier | `werk/scherm.js:4821` |
| tabel `seizoen` | `migraties/1086-seizoen.sql:22` |
