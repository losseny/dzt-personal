# HRO-10 De harde cijfers en de stand op één regel

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per medewerker telt de server feiten uit andere modules over de laatste vier weken en sinds de start: plus- en minpunten, werkdagen met uren, weken op tijd ingediend, afgeronde taken en tickets, Learning, het gemiddelde check-in-cijfer, open werk nu, seizoenspunten en plus en min per maand. De stand is één regel tekst zonder samengesteld cijfer.
- **Stand in v1:** aan; alleen lezen (`hr/cijfers.mjs:1-7`).
- **Wie:** alleen de eigenaar (via de HR-routes); Claude via `hr_lezen`.
- **Schermen:** portaal `/#hr/<id>`, de kaart met cijfers (`hrCijfers`, `portaal/portaal.js:2526-2547`) en de stand vet in de kop (`portaal/portaal.js:2745`); portaal `/#hr`, de stand per kaart (`portaal/portaal.js:2625`).
- **Routes, functie of taak:** in `GET /api/hr` (stand) en `GET /api/hr/:id` (cijfers en stand) (`hr/routes.mjs:33`, `hr/routes.mjs:58-59`, `hr/routes.mjs:83-84`); functies `leesCijfers` (`hr/cijfers.mjs:43`), `telVenster` (`hr/cijfers.mjs:19`), `standRegel` (`hr/kern.mjs:101`).
- **Regels:**
  - Vandaag in Europe/Amsterdam; het venster van vier weken begint 27 dagen voor vandaag (`hr/cijfers.mjs:44`); een venster telt tot en met gisteren (`hr/cijfers.mjs:20`).
  - De start is de startdatum uit de map, anders de eerste dag met uren, anders het begin van het venster (`hr/cijfers.mjs:76`).
  - Zonder account alleen plus en min (`hr/cijfers.mjs:22`).
  - Werkdagen zonder weekend en feestdagen (`hr/cijfers.mjs:16`, `hr/cijfers.mjs:26`); dagen met uren uit `uur` (`hr/cijfers.mjs:51`).
  - Een week telt als op tijd als hij voor maandag 12:00 na die week is ingediend (`hr/cijfers.mjs:52-53`); alleen weken die al voorbij zijn (`hr/cijfers.mjs:24-25`).
  - Afgerond: werkitems met status `klaar` die geen `taak` zijn en projectstappen op `klaar` (`hr/cijfers.mjs:54-57`).
  - Learning: alleen status en datums van opdrachten en stukken, gelezen met de rechten van de eigenaar (`hr/cijfers.mjs:61-71`, commentaar `hr/cijfers.mjs:6`).
  - Check-in: alleen het gemiddelde cijfer van `feedback` met soort `week`, op één decimaal (`hr/cijfers.mjs:34-35`, `hr/cijfers.mjs:58`).
  - Nu: open, over de datum en stil uit `werk/signalen.mjs` (`hr/cijfers.mjs:59`, `hr/cijfers.mjs:92`); punten en plaats van het lopende kwartaal uit `seizoen/routes.mjs` (`hr/cijfers.mjs:60`, `hr/cijfers.mjs:90-93`).
  - Plus en min per maand vanaf de start of het eerste punt, hooguit de laatste 12 maanden (`hr/cijfers.mjs:83-89`, `hr/cijfers.mjs:93`).
  - Een bron die niet te lezen is, valt weg; in het log alleen de foutcode (`hr/cijfers.mjs:47`).
  - De stand: "4 weken: <min> min, <plus> plus", met dagen zonder uren, taken over de datum, stil en beoordeelde opdrachten als die bron er is (`hr/kern.mjs:101-108`).
  - Het scherm toont twee tabellen (laatste 4 weken en sinds de start), een regel Nu en Seizoen, staafjes per maand en de zin "Feiten uit het portaal, geen oordeel en geen totaalcijfer." (`portaal/portaal.js:2537-2546`).
- **Gegevens:** leest `hr_item`, `uur`, `uur_week`, `werkitem`, `projectstap`, `feedback`, `learning.stuk`, `learning.inlevering`, `learning.extra`; plus wat `leesOpenWerk` en `seizoenStand` lezen `[onbekend]` (niet gelezen).
- **Toets:** `hr/toets.mjs:26-43` (venster en stand, geen samengesteld cijfer), `hr/toets.mjs:139-151`.
- **Zekerheid:** `[gecontroleerd]` voor `hr/cijfers.mjs` en `hr/kern.mjs`; wat de functies uit andere modules precies tellen is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesCijfers`, `telVenster`, `standRegel`, `hrCijfers` | `hr/cijfers.mjs:43`, `hr/cijfers.mjs:19`, `hr/kern.mjs:101`, `portaal/portaal.js:2526` |
