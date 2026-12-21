# PRF-25 De stand van het seizoen: de ranglijst

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een ranglijst per kwartaal van het team met punten per bron (tickets, taken, uren, Learning), de prijs voor nummer één en de tabel hoe je punten verdient. Elk kwartaal begint op nul.
- **Stand in v1:** aan; geen flag in de route (`seizoen/routes.mjs:55-60`). `[gecontroleerd]`.
- **Wie:** de eigen kring (`seizoen/routes.mjs:53`, `hulp.mjs:13-14`). De eigenaar staat in de lijst zonder plaats (`seizoen/routes.mjs:37`, `seizoen/routes.mjs:46`).
- **Schermen:** Werk, `#seizoen` (`seizoen`, `werk/scherm.js:4815-4846`; menu `werk/scherm.js:4949`, alleen in de lade `werk/scherm.js:4950`). Werk, Mijn werk: één regel met de eigen plaats (`seizoenRegel`, `werk/scherm.js:4806-4814`, `werk/scherm.js:421`). Het portaal, Home: het paneel Seizoen met de eerste vijf en de eigen regel (`portaal/portaal.js:455-462`). Command: een kaart op `#jedag` en op Vandaag (`seizoenKaart`, `app.js:3814-3823`, `app.js:1453`, `app.js:3795`).
- **Routes, functie of taak:** `GET /api/seizoen` (`seizoen/routes.mjs:55-60`); `seizoenStand` (`seizoen/routes.mjs:26-50`); `kwartaalVan` (`seizoen/routes.mjs:18-22`); gekoppeld in `server.mjs:1025`.
- **Regels:** Het seizoen is het kwartaal van vandaag in Nederlandse tijd (`seizoen/routes.mjs:18-22`); de route kent alleen het lopende kwartaal (`seizoen/routes.mjs:57`). De stand telt de punten uit de view `seizoen_punt` (PRF-26) binnen het kwartaal op per persoon: tickets, taken, uren (met daarin de bronnen `week`, `uren` en `checkin`) en Learning (`seizoen/routes.mjs:28-36`). Learning telt per week hooguit 15 punten (`seizoen/routes.mjs:11`, `seizoen/routes.mjs:29-31`). Iedereen uit de kring staat erop, ook met nul punten, op punten en dan op naam (`seizoen/routes.mjs:41-43`). Gelijke punten geven dezelfde plaats; de eigenaar telt niet mee voor de plaatsen (`seizoen/routes.mjs:44-48`). Het antwoord bevat het kwartaal met begin en eind, de beloning, de tabel `PUNTEN`, de stand met het fotostempel, het eigen id en `magBeloning` en `magMoeilijkheid` (`seizoen/routes.mjs:40`, `seizoen/routes.mjs:59`). Het pad staat in `WERK_PAD` en `PORTAAL_PAD` en in `STAGIAIR_ROUTES` (`server.mjs:250`, `server.mjs:267`, `server.mjs:328`); in `UREN_PAD` staat het niet (`server.mjs:239`). De route staat in `ZONDER_BON` (`server.mjs:1116`). Het scherm toont de week van het seizoen, het aantal resterende dagen en een balk per persoon (`werk/scherm.js:4818-4820`, `werk/scherm.js:4830`). De module hr-en-offboarding gebruikt `seizoenStand` ook (`hr/cijfers.mjs:9`, `hr/cijfers.mjs:60`).
- **Gegevens:** leest `seizoen_punt` (view), `seizoen`, `gebruiker`, `profiel`.
- **Toets:** `seizoen/toets.mjs:77`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/seizoen'`, `seizoenStand`, `kwartaalVan` | `seizoen/routes.mjs:55`, `seizoen/routes.mjs:26`, `seizoen/routes.mjs:18` |
| `PUNTEN`, `LEARNING_PER_WEEK` | `seizoen/routes.mjs:12`, `seizoen/routes.mjs:11` |
| `seizoen`, `seizoenRegel` in Werk | `werk/scherm.js:4815`, `werk/scherm.js:4806` |
| het paneel op Home | `portaal/portaal.js:455` |
| `seizoenKaart` | `app.js:3814` |
