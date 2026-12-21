# KTM-41 LinkedIn-leads importeren en uitsluiten

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een geplande taak buiten het portaal zoekt leads op LinkedIn en levert ze aan als lijst; het portaal keurt ze en zet ze als voorstel op het bureau van marketing. Een lead bij een klant, een eindklant van een integrator of een bedrijf op de eigen uitsluitlijst wordt meteen als nee vastgelegd.
- **Stand in v1:** aan via het script `npm run kantoor:leads` (`scripts/kantoor-leads.mjs:1-4`); er is geen route. Vanuit het portaal gaat nooit iets naar LinkedIn (`kantoor/leads.mjs:4`). `[gecontroleerd]`
- **Wie:** wie het script draait; de geplande taak en Claude in de browser van de eigenaar (`kantoor/leads.mjs:2-3`).
- **Schermen:** geen; de leads staan daarna op het bureau van marketing (KTM-42).
- **Routes, functie of taak:** `importeer` (`kantoor/leads.mjs:80-96`); `keurLead` (`kantoor/leads.mjs:17-31`); `uitsluiting`, `uitsluitLijst`, `sluitUit` (`kantoor/leads.mjs:45-73`).
- **Regels:** hooguit `MAX_PER_IMPORT` = 15 per keer (`kantoor/leads.mjs:10`, `kantoor/leads.mjs:84`). Het profiel wordt genormaliseerd naar één vorm en moet een `linkedin.com/in/`-adres zijn (`kantoor/leads.mjs:20-22`). Markt en bron uit vaste lijsten; residential en hospitality alleen via een introductie, ook als databaseregel (`kantoor/leads.mjs:8-9`, `kantoor/leads.mjs:27`, `migraties/203-kantoor-lead.sql:21`). Notitie 10 tot 200 tekens; onzichtbare stuurtekens eruit (`kantoor/leads.mjs:13-14`, `kantoor/leads.mjs:28-29`). Een profiel komt maar één keer: ook een eerdere nee komt niet terug (`kantoor/leads.mjs:76-78`, `migraties/203-kantoor-lead.sql:7`). Uitsluiten: de woorden van de kortste naam staan aaneengesloten in de andere, zonder rechtsvorm en de kortste naam heeft een woord van minstens vier tekens (`kantoor/leads.mjs:35-55`). De eigen lijst staat in `instelling` `leads_uitsluiten` (`kantoor/leads.mjs:60`, `kantoor/leads.mjs:66-73`).
- **Gegevens:** schrijft `kantoor_lead`, `instelling`; leest `klant`.
- **Toets:** `kantoor/toets.mjs:1014`, `kantoor/toets.mjs:1028`.
- **Zekerheid:** `[gecontroleerd]`; de geplande zoektaak zelf staat buiten de repo `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importeer`, `keurLead`, `uitsluiting`, `uitsluitLijst`, `sluitUit`, `MARKTEN` | `kantoor/leads.mjs:80`, `kantoor/leads.mjs:17`, `kantoor/leads.mjs:45`, `kantoor/leads.mjs:58`, `kantoor/leads.mjs:66`, `kantoor/leads.mjs:8` |
