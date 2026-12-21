# ACH-02 Een ronde draaien: nooit twee tegelijk, met time-out en foutcode

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het register draait één ronde van een taak, weigert een tweede ronde zolang de eerste loopt, kapt een ronde die niet eindigt af als fout en legt de stand of de foutcode vast.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; de timer van ACH-01, het wekken van ACH-07 en losse aanroepen van `achtergrond.ronde` in de server (`server.mjs:1747`, `server.mjs:1750`, `server.mjs:2270`, `server.mjs:2289`).
- **Schermen:** geen scherm; de uitkomst staat in ACH-13.
- **Routes, functie of taak:** geen route; functie `ronde(naam, fn)` (`achtergrond.mjs:144-188`).
- **Regels:**
  - Een naam die niet is aangemeld of bewaard geeft een fout met code `onbekende_taak` (`achtergrond.mjs:145-146`).
  - Loopt de taak al (`bezig` gevuld), dan gebeurt er niets (`achtergrond.mjs:147`).
  - Bij de start worden `bezig` en `poging` op het tijdstip van nu gezet (`achtergrond.mjs:149`).
  - De ronde loopt tegen een wekker van `maxRonde(elk)`, standaard het grootste van drie intervallen en een uur; loopt de wekker af, dan is de uitkomst een fout met code `time_out` (`achtergrond.mjs:136`, `achtergrond.mjs:155-157`).
  - De stand komt uit wat de ronde teruggeeft: een tekst, `status` of `gedaan` (`achtergrond.mjs:158`). Geeft de ronde een lijst, dan telt het eerste element dat niets opleverde, anders `ok` (`achtergrond.mjs:64-65`).
  - Een stand telt als fout als hij `fout` is of past op `NIETS_GELUKT`: begint met `geen` of `niet` gevolgd door een spatie of streepje laag, of is precies `budget_op`, `mislukt`, `onbekend` of `fout` (`achtergrond.mjs:29`, `achtergrond.mjs:160`).
  - Bij de stand `fout` is de foutcode het veld `code` van het antwoord, afgekapt op 80 tekens (`achtergrond.mjs:160`).
  - Gooit de ronde een uitzondering, dan wordt alleen een code bewaard: `code`, anders `status`, anders de naam van de fout, afgekapt op 80 tekens. In het log komen het tijdstip, de taaknaam en die code, nooit de melding (`achtergrond.mjs:164-172`).
  - Na afloop wordt `bezig` leeg; een ronde zonder uitkomst telt als `fout` (`achtergrond.mjs:173-177`).
- **Gegevens:** de stand per taak in het geheugen (velden `poging`, `bezig`, `stand`, `succes`, `fout`, `fout_op`), bewaard via ACH-06.
- **Toets:** `achtergrond.mjs:289-310`, `achtergrond.mjs:416-430`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ronde` | `achtergrond.mjs:144` |
| `NIETS_GELUKT`, `mislukt`, `standVan` | `achtergrond.mjs:29`, `achtergrond.mjs:64`, `achtergrond.mjs:65` |
| De wekker van de ronde | `achtergrond.mjs:155-157` |
