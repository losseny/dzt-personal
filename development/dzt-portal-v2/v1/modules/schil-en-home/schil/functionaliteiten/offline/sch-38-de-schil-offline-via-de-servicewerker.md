# SCH-38 De schil offline: de pagina en haar onderdelen uit een cache

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gedeelde bouwsteen voor de servicewerkers van Home en Learning. Hij bewaart de pagina en haar onderdelen en geeft ze terug als het netwerk niets geeft, zodat het portaal zonder verbinding opent.
- **Stand in v1:** alleen als op het toestel de cache `dzt-portaal-aan` bestaat (`schilwerker.js:13-14`, `schilwerker.js:35`); die maakt de pagina aan als `portaal_offline` waar is (`portaal/portaal.js:40`, `learning.js:23`). Dus achter de flag `portaal.offline` (beginwaarde `false`, `migraties/1194-portaal-offline.sql:6`). `[gecontroleerd]`.
- **Wie:** wie offline aan heeft op het toestel.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** statisch `GET /schilwerker.js` (`server.mjs:1195`). `self.dztSchilwerker({ schil, pad, delen, zelf })` (`schilwerker.js:12`), geladen met `importScripts` door `portaal/sw.js:28-29` en `learning/sw.js:9-10`.
- **Regels:** de werker raakt alleen een `GET` van het eigen adres; nooit een pad dat met `/api/` begint, nooit zichzelf en nooit `/schilwerker.js` (`schilwerker.js:30`). Een navigatie alleen naar het eigen pad; een onderdeel alleen als het in `delen` staat (`schilwerker.js:32`). Zonder de cache `dzt-portaal-aan` gaat alles gewoon naar het netwerk (`schilwerker.js:35`). Netwerk eerst: een navigatie krijgt de cache als het netwerk na 3000 ms niets gaf, bij status 502 tot en met 530 of bij een fout (`schilwerker.js:53-58`). Kwam de pagina uit de cache, dan komen haar onderdelen ook uit de cache; dat wordt per client alleen in het geheugen van de werker onthouden (`schilwerker.js:26-27`, `schilwerker.js:36`, `schilwerker.js:46`). Alleen een geslaagd antwoord van het type `basic` zonder omleiding gaat de cache in (`schilwerker.js:15`, `schilwerker.js:39`). Bij installeren en op het bericht `dzt-vooraf` worden de pagina en alle onderdelen vooraf opgehaald (`schilwerker.js:17-19`, `schilwerker.js:25`). Bij activeren gaan oudere caches met hetzelfde voorvoegsel weg (`schilwerker.js:13`, `schilwerker.js:21`).
- **Gegevens:** geen tabel. Cache-opslag met de naam uit `schil` (bijvoorbeeld `dzt-portaal-1`, `portaal/sw.js:29`) en het merkteken `dzt-portaal-aan`.
- **Toets:** `portaal/toets.mjs:462-481`.
- **Zekerheid:** `[gecontroleerd]`; `portaal/sw.js` en `learning/sw.js` zijn alleen op de aanroep gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `self.dztSchilwerker` | `schilwerker.js:12` |
| `vooraf`, `magSchil`, `goed` | `schilwerker.js:17`, `schilwerker.js:14`, `schilwerker.js:15` |
| de `fetch`-luisteraar | `schilwerker.js:28` |
