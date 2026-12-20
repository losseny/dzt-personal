# Uren: flags en instellingen

**Module:** [Uren](uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `uren.automatisch` | Aan: de assistent schrijft zekere uren voor de eigenaar en de agenda-automaat slaat hem over. Uit: schaduw | false | `migraties/029-uren-assistent.sql:20-21`; `uren.mjs:693`, `uren.mjs:736` |
| `uren.reisvraag` | Aan: de reisherkenning uit de agenda draait en geeft een reisvraag | false | `migraties/1155-uren-reisvraag.sql:5-6`; `uren.mjs:413` |
| `uren.reisrij` | Aan: de reisrij in de Uren-app, voor de eigenaar | false | `migraties/1185-reisrij.sql:27`; `urenapp/routes.mjs:50` |
| `uren.reisrij.team` | Aan, samen met `uren.reisrij`: de reisrij voor iedereen | false | `migraties/1185-reisrij.sql:28`; `urenapp/routes.mjs:50` |
| `uren.offline` | Aan: kopie en wachtrij op het toestel, voor de eigenaar | false | `migraties/1188-uren-offline.sql:6`; `urenapp/routes.mjs:52` |
| `uren.offline.team` | Aan, samen met `uren.offline`: offline voor iedereen | false | `migraties/1188-uren-offline.sql:7`; `urenapp/routes.mjs:52` |
| `uren.herinnering` | Aan: de herinnering wordt verstuurd | false | `migraties/998-uren-herinnering.sql:21`; `urenapp/herinnering.mjs:16`, `urenapp/herinnering.mjs:20` |
| `uren.herinnering.schaduw` | Aan, met `uren.herinnering` uit: alleen vastleggen wie een herinnering zou krijgen | true | `migraties/998-uren-herinnering.sql:22`; `urenapp/herinnering.mjs:20` |

De stand van deze vlaggen in productie is `[onbekend]`: het is inhoud van de database.

Instellingen per persoon of per toestel:

- `gebruiker.agenda_auto`: de agenda-automaat voor die medewerker (`migraties/010-agenda-per-persoon.sql:4`).
- `gebruiker.uren_week`: de normuren, in Beheer te zetten als tekst van 0 tot 80 met hooguit één decimaal (`migraties/001-basis.sql:11`, `server.mjs:767-768`).
- `learning.profiel.keurder`: `begeleider` of `eigenaar` voor de week van een stagiair (`migraties/991-stagiair-uren.sql:12`).
- `push_toestel.uren`: de herinnering op dat toestel (`migraties/998-uren-herinnering.sql:6`).
- Op het toestel (`localStorage`): `uren.off.*` (offline), `uren.waar` (de laatste keuze bij Waar, `urenapp/urenapp.js:771`, `urenapp/urenapp.js:1136`), `uren.vertrek.later` (`urenapp/urenapp.js:638-641`), `uren.moment.<week>` (`urenapp/urenapp.js:602-603`).
- Omgeving: `UREN_PG` zet de twee automaten en het model van Zeg het uit (`server.mjs:2262`, `server.mjs:949`). `PROEF_REIS` en `PROEF_OFFLINE` zetten in de proef de vlaggen aan (`scripts/proef.mjs:132-138`).

Vaste grenzen in de code: import hooguit 2000 regels en 3.000.000 bytes (`urenimport.mjs:19-20`); werk zonder tijd 30 minuten (`uren.mjs:574`); leren uit 180 dagen (`uren.mjs:238`); de agenda-automaat drie dagen terug (`uren.mjs:734`); de reisvraag 14 dagen ruimer lezen en zeven dagen tonen (`uren.mjs:434`); Zeg het 30 keer per dag (`urenapp/routes.mjs:291`); de herinnering van 17:00 tot 20:00 (`urenapp/herinnering.mjs:17`); de kopie op het toestel 14 dagen (`urenapp/offline.js:89`).
