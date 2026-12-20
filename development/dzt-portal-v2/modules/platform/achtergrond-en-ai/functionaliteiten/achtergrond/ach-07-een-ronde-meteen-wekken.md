# ACH-07 Een ronde meteen wekken

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een route of een ronde kan de ronde van een taak meteen laten starten in plaats van op de volgende tik te wachten. `wekNa` wacht eerst tot een rij in de database zichtbaar is.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; de code van andere modules roept het aan.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `wek(naam)` (`achtergrond.mjs:249`), `wekNa(db, naam, sql, params)` (`achtergrond.mjs:255-260`), binnen het register `wekNu` (`achtergrond.mjs:205-211`). Aanroepen: `server.mjs:2302`, `server.mjs:2309`, `deel/routes.mjs:50`, `deel/routes.mjs:104`, `werk/projectnotitie.mjs:145`, `werk/projectnotitie.mjs:196`, `werk/projectnotitie.mjs:213`, `werk/projectnotitie.mjs:231`, `werk/projectnotitie.mjs:240`.
- **Regels:**
  - Een naam zonder aangemelde ronde doet niets (`achtergrond.mjs:206-207`).
  - Loopt de ronde al, dan wordt de naam onthouden en start er precies één ronde zodra de lopende klaar is (`achtergrond.mjs:208`, `achtergrond.mjs:176`).
  - Zonder lopend register (toetsen, losse scripts) doet `wek` niets en geeft `wekNa` meteen terug (`achtergrond.mjs:247-249`, `achtergrond.mjs:255`).
  - `wekNa` vraagt hooguit 20 keer met 250 milliseconden ertussen of de vraag een rij geeft; een fout van de vraag telt als geen rij. Zodra er een rij is, volgt `wek`; daarna kijkt hij niet meer (`achtergrond.mjs:256-259`).
  - `wek` wijst naar het register dat het laatst met `maakAchtergrond` is gemaakt (`achtergrond.mjs:211`).
- **Gegevens:** `wekNa` leest wat de meegegeven vraag leest; schrijft niets.
- **Toets:** `achtergrond.mjs:437-453`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wekNu`, `wek`, `wekNa` | `achtergrond.mjs:205`, `achtergrond.mjs:249`, `achtergrond.mjs:255` |
| De rondes die zichzelf wekken | `server.mjs:2298-2309` |
