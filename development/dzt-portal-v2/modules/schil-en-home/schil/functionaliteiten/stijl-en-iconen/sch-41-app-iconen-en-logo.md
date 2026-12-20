# SCH-41 App-iconen en het witte logo

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de iconen voor het beginscherm in drie maten en het witte logo dat de schermen en de mail in huisstijl gebruiken.
- **Stand in v1:** aan; geen flag (`server.mjs:1204`, `server.mjs:1207`). `[gecontroleerd]`.
- **Wie:** iedereen; `/logo-wit.png` wordt zonder aanmelding geserveerd (`server.mjs:1326`); de iconen staan in de lijsten van de adressen van Learning, Uren, Werk en Sales (`server.mjs:235`, `server.mjs:241`, `server.mjs:251`, `server.mjs:257`).
- **Schermen:** geen eigen scherm; de manifesten en `apple-touch-icon` in de pagina's verwijzen ernaar (`index.html:3`).
- **Routes, functie of taak:** statisch `GET /icoon-180.png`, `GET /icoon-192.png`, `GET /icoon-512.png` (`server.mjs:1207`) en `GET /logo-wit.png` (`server.mjs:1204`). Het script `iconen/maak-iconen.py` maakt de iconen; het draait niet in de server.
- **Regels:** `maak-iconen.py` tekent het patroon als SVG op een vol vierkant in de kleur `#0f2a3d` met lijnen in `#1C9EB3` (`iconen/maak-iconen.py:8-15`), schrijft `icoon.svg` (`iconen/maak-iconen.py:16`) en rendert met PyMuPDF de maten 180, 192 en 512 (`iconen/maak-iconen.py:17-19`). `logo-wit.png` wordt door dit script niet gemaakt; waar het vandaan komt is `[onbekend]` (het staat niet in `huisstijl/bron.json`). De mail in huisstijl verwijst naar het logo op een vast adres van de host van het klantportaal (`huisstijl/mail.mjs:14`).
- **Gegevens:** geen.
- **Toets:** `toets.mjs:2571` (de drie iconen zijn een PNG en bereikbaar); `marketing/toets.mjs:101` (`/logo-wit.png`).
- **Zekerheid:** `[gecontroleerd]`; de herkomst van `logo-wit.png` is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `iconen/maak-iconen.py` | `iconen/maak-iconen.py:1` |
| `STATISCH` | `server.mjs:1204`, `server.mjs:1207` |
| `LOGO_WIT` | `huisstijl/mail.mjs:14` |
