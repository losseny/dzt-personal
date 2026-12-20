# PRF-20 De eigen stand voor vandaag zetten

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega geeft met één tik aan waar hij vandaag is: kantoor, thuis, weg of vrij. De keuze gaat die dag voor zijn agenda; de volgende dag telt de agenda weer.
- **Stand in v1:** aan; geen flag (`kantoorscherm/routes.mjs:132-148`). `[gecontroleerd]`.
- **Wie:** de eigen kring: ingelogd, geen agent en een rol die niet in `BUITEN_KRING` staat (`hulp.mjs:13-14`); alleen de eigen stand (`kantoorscherm/routes.mjs:133`, `kantoorscherm/routes.mjs:139`, `kantoorscherm/routes.mjs:144-146`).
- **Schermen:** het portaal, Home: de kaart Vandaag (`aanwezigKaart`, `portaal/portaal.js:1213-1230`; geplaatst in `portaal/portaal.js:749`, `portaal/portaal.js:781`, `portaal/portaal.js:794`). Het portaal, `#team`: dezelfde kaart onder Waar ben je, alleen als het teambord aan staat (`portaal/portaal.js:1444-1447`). `/board`: de knoppen Jij vandaag (`kantoorscherm/board.js:26-30`). Het portaal, `#wieiswaar`: alleen de knop Op kantoor (`portaal/portaal.js:1484-1489`).
- **Routes, functie of taak:** `GET /api/aanwezigheid`, het veld `mijn` (`kantoorscherm/routes.mjs:132-137`); `POST /api/aanwezigheid` (`kantoorscherm/routes.mjs:138-148`).
- **Regels:** Alleen het veld `stand`; een ander veld geeft 400 (`kantoorscherm/routes.mjs:140-141`). De waarde is een van `STANDEN` of `null` (`kantoorscherm/routes.mjs:142`, `kantoorscherm/aanwezig.mjs:20`). Per persoon één rij, die bij een nieuwe keuze wordt overschreven met de dag van vandaag; `null` wist de rij (`kantoorscherm/routes.mjs:143-146`). Bij het lezen telt alleen een rij met de dag van vandaag (`kantoorscherm/routes.mjs:83`). Met `?kort=1` geeft de route alleen de eigen stand (`kantoorscherm/routes.mjs:134`). De route schrijft geen audit (`kantoorscherm/routes.mjs:138-148`). Op de schermen zet een tweede tik op dezelfde knop de keuze weer uit (`portaal/portaal.js:1221`, `kantoorscherm/board.js:28`). De kaart op Home toont een regel over het koppelen van de agenda als die niet gekoppeld is en er niets gekozen is (`portaal/portaal.js:1223-1228`). Het pad staat in `PORTAAL_PAD` (`server.mjs:267`).
- **Gegevens:** leest, schrijft en wist `aanwezig_zelf`.
- **Toets:** `kantoorscherm/toets.mjs:177`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/aanwezigheid'`, `'GET /api/aanwezigheid'` | `kantoorscherm/routes.mjs:138`, `kantoorscherm/routes.mjs:132` |
| `aanwezigKaart` | `portaal/portaal.js:1213` |
| `zet` op het board | `kantoorscherm/board.js:14` |
| tabel `aanwezig_zelf` | `migraties/1327-aanwezig-zelf.sql:5` |
