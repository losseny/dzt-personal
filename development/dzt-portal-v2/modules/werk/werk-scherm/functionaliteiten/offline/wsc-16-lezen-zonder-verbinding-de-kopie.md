# WSC-16 Lezen zonder verbinding: de kopie

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zonder verbinding toont de schil de bewaarde kopie van precies het pad dat een scherm vraagt, tot 14 dagen na de laatste keer dat die kopie van de server kwam. Met verbinding wordt een bestaande kopie bij elke GET vanzelf ververst.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen met een kopie op het toestel.
- **Schermen:** elk scherm waarvan het pad een kopie heeft; de offlinebalk toont "Offline · bewaard <tijd>" (`werk/scherm.js:120`).
- **Routes, functie of taak:** `OFFLINE.terugval` (`werk/offline.js:267-273`), `OFFLINE.vers` (`werk/offline.js:275-278`), `magBewaren` (`werk/offline.js:42`), `ontdoe` (`werk/offline.js:44-52`).
- **Regels:**
  - Alleen deze paden: `/api/ik`, `/api/lijsten`, de vijf paden van een project; met `portaal_offline` ook de drie paden van Mijn werk; nooit een pad met `wachtwoord` (`werk/offline.js:37-42`).
  - Wat eruit gaat voor het bewaren: `team` uit `/api/werk?filter=mijn`; `geld` uit een project (wordt `null`); uit de documentatie de regels van de soort `toegang` en de velden `login`, `wachtwoord`, `ip` en `kabels` (`werk/offline.js:26-27`, `werk/offline.js:44-52`).
  - Kopieën van voor 20 november 2026 worden bij de start één keer opnieuw ontdaan (merk `#ontdaan`) (`werk/offline.js:183-187`).
  - Een kopie zonder geldige tijd of ouder dan 14 dagen wordt niet getoond: "Offline: dit stond langer dan 14 dagen zonder verbinding op dit toestel en telt niet meer." Zonder kopie: "Offline: dit staat niet op dit toestel" (`werk/offline.js:136-137`, `werk/offline.js:268-270`).
  - Zonder verbinding wordt nooit iets weggehaald, ook geen te oude kopie (`werk/offline.js:210-211`, `werk/toets-offline.mjs:225`).
  - De laatste drie dagen zegt de balk hoeveel dagen een kopie nog te zien is (`werk/scherm.js:118-120`, `werk/offline.js:139`).
  - Een browser zonder IndexedDB (privévenster): alles werkt alleen met verbinding (`werk/offline.js:141`, `werk/offline.js:189`).
- **Gegevens:** IndexedDB `kopie` (sleutel `pad`, met `data` en `op`), `beeld` (`werk/offline.js:144-151`).
- **Toets:** `werk/toets-offline.mjs:22-44`, `werk/toets-offline.mjs:199-230`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `terugval`, `vers` | `werk/offline.js:267`, `werk/offline.js:275` |
| `magBewaren`, `ontdoe`, `GEHEIM`, `NETWERK` | `werk/offline.js:42`, `werk/offline.js:44`, `werk/offline.js:26-27` |
| `HOUDBAAR`, `telt`, `dagenOver` | `werk/offline.js:136-139` |
