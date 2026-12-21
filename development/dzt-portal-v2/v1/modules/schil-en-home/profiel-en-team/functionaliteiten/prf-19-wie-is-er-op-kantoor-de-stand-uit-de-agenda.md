# PRF-19 Wie is er op kantoor: de stand uit de agenda

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem leidt per collega één stand voor dit moment af: kantoor, thuis, weg of vrij, met hooguit één tijd. Het uitgangspunt is kantoor tenzij de agenda iets anders zegt.
- **Stand in v1:** aan; geen flag (`kantoorscherm/aanwezig.mjs:45-92`). `[gecontroleerd]`.
- **Wie:** de uitkomst gaat naar wie het dashboard mag zien (PRF-15) en naar het board (PRF-21).
- **Schermen:** `/dashboard`, de strook Wie is er (`kantoorscherm/scherm.html:58`, `kantoorscherm/scherm.js:81-93`); `/board` (PRF-21).
- **Routes, functie of taak:** geen eigen route: `standVan` (`kantoorscherm/aanwezig.mjs:45-80`), `aanwezigheid` (`kantoorscherm/aanwezig.mjs:86-92`), `buitenWerktijd` (`kantoorscherm/aanwezig.mjs:26-29`); geleverd in `GET /api/dashboard` (veld `aanwezig`, `kantoorscherm/routes.mjs:121-123`) en `GET /api/aanwezigheid` (veld `board`, `kantoorscherm/routes.mjs:136`).
- **Regels:** Buiten werktijd geen stand: voor 08:00, vanaf 18:00, in het weekend en op een feestdag (`kantoorscherm/aanwezig.mjs:21`, `kantoorscherm/aanwezig.mjs:26-29`, `kantoorscherm/aanwezig.mjs:87`). Een gemeten stand gaat voor de agenda: de eigen keuze van vandaag (PRF-20) en voor de eigenaar het wifi-seintje van de module werknemers-en-locatie, dat alleen telt als het beleid `aanwezig` op `aan` staat (`kantoorscherm/routes.mjs:75-81`, `kantoorscherm/routes.mjs:98`, `kantoorscherm/aanwezig.mjs:90`). Zonder gekoppelde agenda: kantoor (`kantoorscherm/aanwezig.mjs:48`). Daarna wint de eerste regel die past. 1 Vrij: een afwezigheid van Google die nu loopt of een item van de hele dag met een vrij-titel (`kantoorscherm/aanwezig.mjs:52-54`). 2 Weg: vanaf de eerste afspraak van vandaag op een echte plek of een reisblok de rest van de dag; eindigt de laatste uiterlijk 12:00 en staat er 's middags geen thuis, dan daarna weer kantoor (`kantoorscherm/aanwezig.mjs:22`, `kantoorscherm/aanwezig.mjs:57-67`). 3 De werklocatie uit Google (thuis; een eigen locatie is weg) of een titel die met thuiswerken begint (`kantoorscherm/aanwezig.mjs:23`, `kantoorscherm/aanwezig.mjs:71-76`). 4 Kantoor, met een tijd als hij later vandaag weg gaat (`kantoorscherm/aanwezig.mjs:79`). Niet meegeteld: geannuleerd, afgewezen en de blokken van DZT Mail (`kantoorscherm/aanwezig.mjs:31-32`); voor regel 2 ook niet wat onder voorbehoud is (`kantoorscherm/aanwezig.mjs:33-34`, `kantoorscherm/aanwezig.mjs:57`). Het antwoord bevat per persoon alleen de voornaam, de stand en de tijd, gesorteerd met kantoor eerst (`kantoorscherm/aanwezig.mjs:88-91`). De functies zelf bewaren niets (`kantoorscherm/aanwezig.mjs:3`). Het teambord en Wie is waar gebruiken allebei `leesTeamVandaag` en `buitenWerktijd` (`teambord/routes.mjs:18-19`, `wieiswaar/routes.mjs:20-21`). Alleen het teambord gebruikt ook `standVan` (`teambord/routes.mjs:19`, `teambord/routes.mjs:58`); Wie is waar bepaalt de plek met eigen regels (`wieiswaar/routes.mjs:7-11`).
- **Gegevens:** leest `gebruiker`, `aanwezig_zelf`, `locatie_aanwezig`, `locatie_beleid`; buiten de database de agenda van elke collega.
- **Toets:** `kantoorscherm/toets.mjs:31-86`.
- **Zekerheid:** `[gecontroleerd]`; `fysiekePlek`, `REIS` (`uren.mjs`), `VRIJ`, `feestdag` (`mail/planblok.mjs`) en `huidig` (`locatie/kern.mjs`) zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `standVan`, `aanwezigheid`, `buitenWerktijd` | `kantoorscherm/aanwezig.mjs:45`, `kantoorscherm/aanwezig.mjs:86`, `kantoorscherm/aanwezig.mjs:26` |
| `STANDEN`, `WERKTIJD`, `OCHTEND_TOT` | `kantoorscherm/aanwezig.mjs:20`, `kantoorscherm/aanwezig.mjs:21`, `kantoorscherm/aanwezig.mjs:22` |
| `leesTeamVandaag`, `standEigenaar`, `zelfStanden` | `kantoorscherm/routes.mjs:90`, `kantoorscherm/routes.mjs:75`, `kantoorscherm/routes.mjs:82` |
