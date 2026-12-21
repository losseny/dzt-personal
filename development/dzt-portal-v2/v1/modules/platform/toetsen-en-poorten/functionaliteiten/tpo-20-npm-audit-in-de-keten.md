# TPO-20 Controle op een kritiek lek in een afhankelijkheid

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de keten draait `npm audit` en wordt rood bij een lek met het niveau kritiek in een afhankelijkheid.
- **Stand in v1:** aan; `npm audit --audit-level=critical` is de tweede stap van `toets:keten` (`package.json:18`), de vierde van de volle keten.
- **Wie:** wie de keten draait.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route en geen eigen code; een commando van npm in `package.json:18`, uitgevoerd door `toets-keten.mjs:45`.
- **Regels:**
  - De stap is rood als `npm audit` met een andere exitcode dan 0 eindigt (`toets-keten.mjs:46`, `toets-keten.mjs:49-52`).
  - De afhankelijkheden die npm nakijkt staan in `package.json:193-199` en `package-lock.json` (module server).
  - Of de stap een netwerkverbinding nodig heeft en wat er zonder verbinding gebeurt, staat niet in de code van het portaal `[onbekend]`.
- **Gegevens:** geen.
- **Toets:** geen.
- **Zekerheid:** `[gecontroleerd]` voor de plaats in de keten; het gedrag van `npm audit` zelf is niet onderzocht `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De stap in de keten | `package.json:18` |
| De regel in de documentatie | `CLAUDE.md:20-22` |
