# CMD-01 De pagina van Command

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één HTML-pagina waarin elk scherm van Command wordt getekend: een kop met merk, zoekknop en menuknop, een zijbalk (breed
  scherm), een lade (menu op de telefoon), een onderbalk (telefoon), het werkvlak `main`, twee vensters (`venster` en `zoekvenster`) en
  twee meldplekken (`toast`, `wl-melding`). Alle opmaak van Command staat in deze pagina.
- **Stand in v1:** aan. Geserveerd op `/` (`server.mjs:1187`) en op het portaal op `/command` (`server.mjs:1587`).
- **Wie:** iedereen die de app mag openen; wat er in het menu komt, zie [CMD-02](cmd-02-het-menu-per-rol.md).
- **Schermen:** `/` op `app.dztechnologies.dev` en `uren.dztechnologies.dev`; `/command` op `portal.dztechnologies.dev`.
- **Routes, functie of taak:** `GET /`, `GET /app.js` (`server.mjs:1187`) en `GET /jedag.js` (`server.mjs:1196`), via `schil` met ETag en `no-cache` (`server.mjs:1281-1289`).
- **Regels:**
  - Kop van de pagina: manifest `/manifest.json`, naam voor het beginscherm "DZT Command", themakleur (`index.html:2-4`).
  - De opmaak staat inline in één `<style>`-blok (`index.html:6-1849`) bovenop `/dzt-app.css` (`index.html:5`), met lagen per onderwerp
    (onder meer Module 1 op regel 138, DZT Mail op 179, Werklijst op 236, Kantoor op 389, de autostand vanaf 1246, de portaalstijl
    `html.cmd-portaal` op 1839-1842).
  - Opbouw van de body: `index.html:1850-1873`; de appbar van het portaal staat er altijd in en is alleen zichtbaar onder
    `html.cmd-portaal` (`index.html:1856`, `index.html:1842`).
  - Scripts in vaste volgorde: `dzt-schil.js`, `inbox.js`, `rekenaar.js`, `mailweergave.js`, `jedag.js`, `offertestatus.js`,
    `urenapp-logica.js`, `sales-schermen.js`, `ritten-schermen.js`, `orders.js`, `app.js`, daarna `locatie-scherm.js`,
    `financien-scherm.js`, `offboarding-scherm.js`, `zoek-scherm.js` (`index.html:1874-1887`). `app.js` leest `globalThis.jeDag`, dus
    `jedag.js` moet ervoor (`jedag.js:7`). `jedag.js` hoort sinds het besluit van Losseny van 21 december 2026 bij de module
    vandaag-en-dag ([vandaag-en-dag](../../../vandaag-en-dag/vandaag-en-dag.md)); Command laadt en serveert het.
  - `app.js` tekent alles via `h()` en nooit met `innerHTML` uit data; alleen vaste SVG's gaan via `innerHTML` (`app.js:1`, `app.js:53`,
    `app.js:59`).
  - Met het toetsenbord open op de telefoon zet de app `--vvh`, `--vvtop` en `--tb` op de pagina, zodat knoppen en venster in beeld
    blijven (`app.js:605-609`).
- **Gegevens:** geen.
- **Toets:** `toets.mjs:2667-2670` (segmentknoppen 44 px, `jedag.js` vóór `app.js`); `toets.mjs:2997-2999` (scripts in `index.html` en in
  de schil van `sw.js`, sales-schermen vóór `app.js`).
- **Zekerheid:** `[gecontroleerd]` voor de opbouw en de scriptvolgorde; de opmaak zelf is alleen op de koppen van de blokken gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Kop en manifest | `index.html:1-5` |
| Opmaak | `index.html:6-1849` |
| Body en scripts | `index.html:1850-1887` |
| Toetsenbord op de telefoon | `app.js:605-609` |
| Serveren | `server.mjs:1187`, `server.mjs:1281-1289` |
