# Ritten en reiskosten: achtergrondtaken

**Module:** [Ritten en reiskosten](ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit de lijst `SOORT` in `achtergrond.mjs` (`achtergrond.mjs:41`) en [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `reiskosten` | regel | `30 * 60e3` | Boekingen uit de mail herkennen, samenvoegen tot reizen en na de reis concepten, todo en werkblok klaarzetten (RIT-25, RIT-26, RIT-27). Doet niets met het beleid `reiskosten.buitenland` op `uit`. Logt alleen als de stand niet `uit` of `niets` is | `server.mjs:1924-1935`, `reiskosten.mjs:75-175` |

De taak loopt via het register `elke` (`server.mjs:1743`) en staat niet in een blok dat afhangt van `UREN_PG` (`server.mjs:1926`).

Geen taak via `elke`, wel op de achtergrond:

| Wat | Wanneer | Vindplaats |
|---|---|---|
| Het voorstel van het model voor open AMEX-regels (`voorstelRonde`, module Bank en AMEX) | Na `POST /api/amexinvoer`, als er een model is; wacht tot de import zichtbaar is | `ritten.mjs:412-417` |
| Vanzelf koppelen aan Amex (`koppelAmex`) | Bij elke rit die geschreven wordt en na elke import; geen taak | `ritten.mjs:218`, `ritten.mjs:230`, `ritten.mjs:241`, `ritten.mjs:407` |
