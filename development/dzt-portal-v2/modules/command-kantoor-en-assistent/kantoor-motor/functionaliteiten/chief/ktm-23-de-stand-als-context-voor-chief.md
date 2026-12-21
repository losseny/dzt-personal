# KTM-23 De stand als context voor Chief

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke vraag aan Chief zet de server vooraan in de context: het moment van de dag, de zakelijke agenda van vandaag en morgen met de logistiek, de open todo's, het werkblok van nu, de uren van deze week, de klant of persoon die genoemd wordt en welke bron niet gelezen is.
- **Stand in v1:** aan. De lezers worden niet gezet als `UREN_PG` gezet is (`server.mjs:633`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** geen eigen scherm; het gesprek met Chief.
- **Routes, functie of taak:** `leesStand` (`kantoor/bronnen.mjs:193-228`); `standItems` (`kantoor/kern.mjs:70-89`); in de POST (`kantoor/routes.mjs:644`, `kantoor/routes.mjs:679-684`); de lezers uit andere modules via `zetLezers` (`kantoor/bronnen.mjs:89-90`, `server.mjs:633-635`); de regels voor Chief in de prompt (`REGELS_CHEF`, `kantoor/motor.mjs:222-228`).
- **Regels:** alleen een getimede afspraak die op die dag vóór 18:00 begint, niet privé of vertrouwelijk, geen sport, reis, lunch of vlucht, met een zakelijk kenmerk (werkblok, sales, zakelijke training, een genodigde met een zakelijk maildomein of een fysieke plek), hooguit 20 (`zakelijkVoorChief`, `kantoor/bronnen.mjs:169-185`, `kantoor/bronnen.mjs:200-201`). Todo's met een privétitel gaan er niet in, hooguit 20 en een todo die rust op Open ook niet (`kantoor/bronnen.mjs:206-207`, `kantoor/bronnen.mjs:225-227`). Uren: de som van `uur.duur_min` van maandag tot vandaag en de norm uit `gebruiker.uren_week` (`kantoor/bronnen.mjs:209-211`). Logistiek alleen bij een zakelijke afspraak en een vertrektijd die voorbij is niet meer (`kantoor/bronnen.mjs:233-245`). Het moment noemt nooit sport, privé, reis, lunch of avond (`momentVoorChief`, `kantoor/kern.mjs:39-61`). Op deze items kan geen actie komen (`kantoor/kern.mjs:66-69`). Een bron die niet gelezen is heet "onbekend, niet leeg" (`kantoor/kern.mjs:85-87`).
- **Gegevens:** leest `uur`, `gebruiker`, `open_rust`, `linear_stil`; de agenda, todo's, het werkblok, het moment en genoemde personen via lezers uit andere modules.
- **Toets:** `kantoor/toets.mjs:455-563`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesStand`, `zakelijkVoorChief`, `logistiekVan`, `standItems`, `momentVoorChief`, `leesGenoemd`, `zetLezers`, `REGELS_CHEF` | `kantoor/bronnen.mjs:193`, `kantoor/bronnen.mjs:172`, `kantoor/bronnen.mjs:233`, `kantoor/kern.mjs:70`, `kantoor/kern.mjs:58`, `kantoor/bronnen.mjs:276`, `kantoor/bronnen.mjs:90`, `kantoor/motor.mjs:222` |
