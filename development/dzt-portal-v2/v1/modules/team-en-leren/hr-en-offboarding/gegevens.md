# HR en offboarding: gegevens

**Module:** [HR en offboarding](hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Eigen tabellen

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `hr_medewerker` | Een map per medewerker: account (optioneel, uniek), naam, e-mail, functie, soort, start, eind, actief, notitie, contracturen per week, verlofrecht per jaar, `row_version` | `migraties/1323-hr.sql:7-21`; `contract_min` en `verlofrecht_min` in `migraties/1550-verlof.sql:11-13` | HR schrijft en leest (`hr/routes.mjs:31`, `hr/routes.mjs:46`, `hr/routes.mjs:68`, `hr/routes.mjs:97`); Verlof leest (`verlof/routes.mjs:137-138`, `verlof/beheer.mjs:15`) |
| `hr_item` | Een item in een map: map, titel, tekst, datum, deadline, status, bron, bestand (naam, type, inhoud), `opdracht_id` (uniek), `weg`, categorie, `row_version` | `migraties/1323-hr.sql:25-45`; mappen `plus` en `min` en `categorie` in `migraties/1333-hr-plus-min.sql:6-9` | HR schrijft en leest (`hr/routes.mjs`); de cijfers lezen plus en min (`hr/cijfers.mjs:49-50`) |

## Gedeelde tabellen

| Tabel | Gemaakt in | Wat deze module ermee doet | Vindplaats |
|---|---|---|---|
| `instelling` | `migraties/011-facturen.sql` | Sleutel `offboarding`: het model van de laatste geslaagde lezing, het tijdstip en de laatste fout | `offboarding/routes.mjs:19`, `offboarding/routes.mjs:41-43`, `offboarding/routes.mjs:54-61` |
| `audit_event` | `migraties/004-audit-en-idempotentie.sql` | Schrijft `hr.map`, `hr.map.wijzig`, `hr.item`, `hr.item.wijzig`, `hr.item.weg`, `hr.item.terug`, `notion.vink` | `hulp.mjs:18-20`; zie [regels-en-grenzen.md](regels-en-grenzen.md) |
| `command_receipt` | `migraties/004-audit-en-idempotentie.sql` | Niet voor HR; wel voor `POST /api/offboarding` | `server.mjs:1137-1140` |
| `gebruiker` | `migraties/001-basis.sql` | Leest: bestaat het account, de rol, collega's zonder map | `hr/routes.mjs:31`, `hr/routes.mjs:37`, `hr/routes.mjs:49-50` |
| `uur` | `migraties/001-basis.sql` | Leest: dagen met uren (cijfers) | `hr/cijfers.mjs:51` |
| `uur_week` | `migraties/009-uren-week.sql` | Leest: weken op tijd ingediend (cijfers) | `hr/cijfers.mjs:52-53` |
| `werkitem` | `migraties/1020-werk.sql` | Leest: afgeronde tickets (cijfers) | `hr/cijfers.mjs:54-55` |
| `projectstap` | `migraties/1046-projectsoort.sql` | Leest: afgeronde projectstappen (cijfers) | `hr/cijfers.mjs:56-57` |
| `feedback` | `migraties/1062-feedback.sql` | Leest: het cijfer van de wekelijkse check-in (cijfers) | `hr/cijfers.mjs:58` |
| `learning.stuk`, `learning.inlevering` | `migraties/961-learning.sql` | Leest: status en datums van opdrachten en stukken (cijfers) | `hr/cijfers.mjs:62-70` |
| `learning.extra` | `migraties/993-learning-extra.sql` | Leest: status en datum van extra opdrachten (cijfers) | `hr/cijfers.mjs:65-66` |

Via `leesOpenWerk` (`werk/signalen.mjs:16`) en `seizoenStand` (`seizoen/routes.mjs:26`) lezen de cijfers nog meer tabellen; welke, is niet gelezen `[onbekend]`.

## Eenheden en vaste afspraken

- Contracturen en verlofrecht in minuten (`hr/kern.mjs:43-45`); het scherm vraagt uren en rekent om met 60 (`portaal/portaal.js:2667-2669`). Leeg betekent onbekend, bij verlofrecht het wettelijk minimum (`hr/kern.mjs:43`).
- Datums als `jjjj-mm-dd` (`hr/kern.mjs:24`); dag van vandaag in Europe/Amsterdam (`hr/cijfers.mjs:44`, `offboarding/routes.mjs:22`).
- Een bestand als bytes in de database (`bytea`), hooguit 7000000 bytes (`migraties/1323-hr.sql:38`).
- `weg` is een tijdstip; leeg betekent niet weggehaald (`migraties/1323-hr.sql:40`, `hr/routes.mjs:25`).
- Elke rij heeft `row_version`, die bij elke wijziging één omhoog gaat (`hr/routes.mjs:98`, `hr/routes.mjs:135`).
- Offboarding heeft geen eigen tabel; het model in `instelling` heeft de vorm `{ model, gelezen, fout }` (`offboarding/routes.mjs:55`, `offboarding/routes.mjs:60`).
