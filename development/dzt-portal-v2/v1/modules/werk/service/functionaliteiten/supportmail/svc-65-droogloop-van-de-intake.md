# SVC-65 Droogloop van de intake

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script dat de SER-issues uit de Linear-intake van de laatste N dagen leest en de regels van de intake (SVC-29, SVC-30) erover laat lopen, om te zien wat de intake ermee zou hebben gedaan. Het schrijft niets, niet in Linear en niet in de database. De uitvoer is een overzicht in Markdown met alleen sleutels, datums, onderwerpen, uitkomsten en de herkende klant; nooit de tekst van een mail (`scripts/intake-droogloop.mjs:1-4`). Gemaakt op 19 december 2026 voor de schaduwweek na 5 januari (`scripts/intake-droogloop.mjs:1`).
- **Stand in v1:** handmatig; geen flag. Het script leest wel `werk.storing` en geeft die stand door aan de regels (`scripts/intake-droogloop.mjs:43`, `scripts/intake-droogloop.mjs:60`). `[gecontroleerd]`.
- **Wie:** wie een terminal op de server heeft; het script opent de database met de rol eigenaar (`scripts/intake-droogloop.mjs:39`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `node scripts/intake-droogloop.mjs [dagen=60] [uitvoer.md]` (`scripts/intake-droogloop.mjs:5`, `scripts/intake-droogloop.mjs:15`); er is geen `npm run` voor dit script in `package.json` (gezocht op de naam). Het gebruikt `nieuwBericht`, `richtingVan` en `titelVan` uit `werk/support.mjs` (`scripts/intake-droogloop.mjs:11`), `importKoppeling` uit `klanten/routes.mjs` (`scripts/intake-droogloop.mjs:9`, `scripts/intake-droogloop.mjs:40-41`) en `EIGENAAR` uit `server.mjs` (`scripts/intake-droogloop.mjs:10`); `server.mjs` start bij een import de server niet (`server.mjs:1694`).
- **Regels:**
  - Linear wordt gelezen met het geheim `linear-lezen`: issues van het team met sleutel `SER`, gemaakt na het begin van het venster, 100 per pagina, hooguit 30 pagina's, met een time-out van 30 seconden per vraag; een fout stopt het script met een code (`scripts/intake-droogloop.mjs:16-36`). Daarna oudste eerst (`scripts/intake-droogloop.mjs:37`).
  - Uit de database alleen de klantkoppeling, de namen van klanten en de flag `werk.storing`; daarna gaat de verbinding dicht (`scripts/intake-droogloop.mjs:39-44`).
  - Alleen wat de supportmail binnenbracht telt: een issue met een maker met e-mail en zonder externe afzender (een collega maakte het) slaat het script over (`scripts/intake-droogloop.mjs:52-53`).
  - Per issue maakt het script een bericht uit titel, omschrijving, externe afzender en hooguit 5 bijlagen, zonder labels en zonder Reply-To (`scripts/intake-droogloop.mjs:20`, `scripts/intake-droogloop.mjs:54`). De richting komt uit `richtingVan` met een vast adres van de supportmailbox (`scripts/intake-droogloop.mjs:55`; adres niet overgenomen).
  - Uitkomst: richting uit wordt `uit_zonder_ticket`; een onderwerp dat zonder Re:, Fw:, Antw: en dergelijke gelijk is aan dat van een eerder issue dat ticket werd, wordt `bij_ticket`; de rest gaat door `nieuwBericht` (ticket of ruis met een merker) (`scripts/intake-droogloop.mjs:46-61`). Het script noemt `bij_ticket` zelf een raming op onderwerp; de echte intake koppelt via het Gmail-gesprek (`scripts/intake-droogloop.mjs:84`, SVC-29).
  - Klant: zeker als `klantZeker` een klant geeft; anders een voorstel (twijfel) uit `klantVan` (`scripts/intake-droogloop.mjs:62-63`). De intake zelf gebruikt voor een freemaildomein `klantVan` en anders `klantZeker` (`werk/support.mjs:117-121`); het script maakt dat onderscheid niet.
  - Per regel alleen sleutel, datum, onderwerp (hooguit 120 tekens), uitkomst, merker, het domein van de afzender en de klantnaam (`scripts/intake-droogloop.mjs:64-65`). Een `|` in een cel wordt `/` (`scripts/intake-droogloop.mjs:72`).
  - Het overzicht heeft de kop Cijfers (gelezen, uit de supportmail, ticket met of zonder klant, ruis per merker, bij een bestaand ticket, van DZT zelf, zonder afzender), een vaste alinea over de grens van de klantherkenning, de tabel Wordt een ticket en de tabel Geen ticket zonder de monitoringmeldingen (`scripts/intake-droogloop.mjs:73-105`). Een vaste zin in de uitvoer noemt namen van klanten (`scripts/intake-droogloop.mjs:100`; namen niet overgenomen).
  - Uitvoer naar het bestand uit het tweede argument, anders naar stdout; de tellingen als JSON naar stderr (`scripts/intake-droogloop.mjs:106-107`).
  - De uitvoer zegt dat de klantherkenning de klanten uit `crm_pagina` neemt (`scripts/intake-droogloop.mjs:77`); of `importKoppeling` die tabel leest, is hier niet nagekeken `[onbekend]`.
- **Gegevens:** leest `klant`, `feature_flag` en wat `importKoppeling` leest; schrijft niets.
- **Toets:** geen toets gevonden (gezocht op de naam van het script).
- **Zekerheid:** `[gecontroleerd]` voor het script. Een uitvoer van 19 december 2026 staat in `docs/intake-droogloop-19dec.md`; `docs/werk-fase1-dennie.md:163-165` en `CLAUDE.md:2555` verwijzen ernaar `[alleen documentatie]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Linear lezen (`Q`, `vraag`) | `scripts/intake-droogloop.mjs:17`, `scripts/intake-droogloop.mjs:21` |
| De regels per issue | `scripts/intake-droogloop.mjs:50-66` |
| Het overzicht | `scripts/intake-droogloop.mjs:73` |
| `nieuwBericht`, `richtingVan`, `titelVan` | `werk/support.mjs:177`, `werk/support.mjs:57`, `werk/support.mjs:112` |
| `importKoppeling` | `klanten/routes.mjs:174` |
