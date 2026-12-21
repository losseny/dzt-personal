# MLN-18 De duur van een werkblok leren uit de aanpassingen

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de duur van een werkblok is de schatting van de weging of een aanname van 30 minuten. Wie een blok zelf langer of korter maakt, leert het systeem dat; na genoeg aanpassingen past het de duur van nieuwe blokken aan. Een regel, geen AI.
- **Stand in v1:** aan, als onderdeel van de ronde (MLN-16). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; de omschrijving van het blok noemt het (`mail/planblok.mjs:168`).
- **Routes, functie of taak:** `duurLeer` (`mail/planblok.mjs:37-42`), `leerDuur` (`mail/planblok.mjs:44-48`), het vastleggen van `gezien_min` (`mail/planblok.mjs:363-368`), het lezen (`mail/planblok.mjs:400-401`).
- **Regels:**
  - De ronde legt per eigen blok in de agenda de duur vast als `gezien_min` op een rij die `gedaan` is, alleen als die anders is dan de geschatte duur; tussen 1 en 1440 minuten (`mail/planblok.mjs:363-368`, `migraties/129-mail-planblok.sql:10`).
  - Vanaf vijf aanpassingen: de mediaan van de verhouding van zijn duur en de schatting over de laatste tien; voor een aanname de mediaan van zijn duur (`mail/planblok.mjs:33`, `mail/planblok.mjs:37-42`).
  - Een geleerde duur wordt afgerond op een kwartier, tussen 15 en 240 minuten (`mail/planblok.mjs:47`).
  - De vraag die de aanpassingen leest, filtert niet op persoon: hij neemt de laatste 40 rijen van iedereen (`mail/planblok.mjs:400-401`). Het commentaar spreekt van "zijn eigen aanpassingen" (`mail/planblok.mjs:17-19`, `mail/planblok.mjs:36`). Zie [verschillen](../../verschillen-documentatie-en-code.md).
- **Gegevens:** schrijft en leest `mail_actie.gezien_min`, `mail_actie.minuten`.
- **Toets:** `mail/toets.mjs:2289` en volgende regels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `duurLeer`, `leerDuur` | `mail/planblok.mjs:37`, `mail/planblok.mjs:44` |
