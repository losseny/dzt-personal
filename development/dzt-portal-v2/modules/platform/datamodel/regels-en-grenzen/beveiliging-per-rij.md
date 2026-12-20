# Datamodel: beveiliging per rij

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Tabellen met `ROW LEVEL SECURITY` (35, uit een telling). FORCE betekent dat ook de eigenaar-rol van de tabel onder de regels valt; ENABLE betekent dat alleen andere rollen eronder vallen, dus de app-rol wel en de eigenaar-rol niet (`migraties/961-learning.sql:11-12`).

| Tabel | Soort | Vindplaats | Regels | Groep |
|---|---|---|---|---|
| `personal_fit.programs` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_fit.sessions` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_fit.calendar_links` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_fit.checkins` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_fit.commands` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_fit.sync_state` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_verbouwing.woning` | FORCE | `migraties/602-verbouwing.sql:50` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_verbouwing.stap` | FORCE | `migraties/602-verbouwing.sql:50` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_verbouwing.taak` | FORCE | `migraties/602-verbouwing.sql:50` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_groei.roadmap` | FORCE | `migraties/605-groei.sql:63` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_groei.fase` | FORCE | `migraties/605-groei.sql:63` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_groei.stap` | FORCE | `migraties/605-groei.sql:63` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_groei.afvink` | FORCE | `migraties/605-groei.sql:63` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_groei.leer_boek` | FORCE | `migraties/607-groei-leren.sql:66` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_groei.leer_stuk` | FORCE | `migraties/607-groei-leren.sql:66` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_groei.leer_herhaal` | FORCE | `migraties/607-groei-leren.sql:66` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_groei.leer_vraag` | FORCE | `migraties/609-groei-leren-vraag.sql:18` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `learning.herhaal` | ENABLE | `migraties/961-learning.sql:151` | `lezen` (SELECT); `zelf_nieuw` (INSERT); `zelf_wijzig` (UPDATE) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.week0` | ENABLE | `migraties/961-learning.sql:151` | `lezen` (SELECT); `zelf_nieuw` (INSERT); `zelf_wijzig` (UPDATE) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.antwoord` | ENABLE | `migraties/961-learning.sql:158` | `zelf` (ALL) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.vraag` | ENABLE | `migraties/961-learning.sql:158` | `zelf` (ALL) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.profiel` | ENABLE | `migraties/961-learning.sql:142` | `lezen` (SELECT); `zetten` (ALL) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.stuk` | ENABLE | `migraties/961-learning.sql:163` | `lezen` (SELECT); `batch` (INSERT); `gelezen` (UPDATE) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.inlevering` | ENABLE | `migraties/961-learning.sql:168` | `lezen` (SELECT); `inleveren` (INSERT); `beoordelen` (UPDATE) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.onboarding` | ENABLE | `migraties/961-learning.sql:174` | `team` (ALL) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.extra` | ENABLE | `migraties/993-learning-extra.sql:23` | `lezen` (SELECT); `zelf_nieuw` (INSERT); `zelf_wijzig` (UPDATE); `keuren` (UPDATE) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.dagtaak` | ENABLE | `migraties/995-dagplan.sql:25` | `lezen` (SELECT); `zelf_af` (INSERT); `zelf_wijzig` (UPDATE); `zelf_terug` (DELETE); `team_nieuw` (INSERT); `team_weg` (UPDATE) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.stukvragen` | ENABLE | `migraties/1001-learning-vragen.sql:20` | `lezen` (SELECT); `zelf_nieuw` (INSERT); `zelf_wijzig` (UPDATE) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `personal_groei.rapport` | FORCE | `migraties/1010-groei-rapport.sql:17` | `eigenaar` (ALL) | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `learning.nieuws_gelezen` | ENABLE | `migraties/1015-nieuws-doel.sql:26` | `lezen` (SELECT); `zelf` (INSERT) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.doel` | ENABLE | `migraties/1015-nieuws-doel.sql:39` | `lezen` (SELECT); `zetten` (INSERT); `wijzigen` (UPDATE); `zelf` (UPDATE) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `vraag` | ENABLE | `migraties/1016-vraag.sql:15` | `lezen` (SELECT); `zelf` (INSERT); `antwoord` (UPDATE) | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `learning.stage` | ENABLE | `migraties/1043-learning-stage.sql:14` | `lezen` (SELECT); `zelf` (ALL) | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `feedback` | ENABLE | `migraties/1062-feedback.sql:36` | `lezen` (SELECT); `zelf` (INSERT); `bijwerken` (UPDATE) | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `dashboard_keuze` | ENABLE | `migraties/1326-dashboardkeuze.sql:13` | `lezen` (SELECT); `zelf` (INSERT); `bijwerken` (UPDATE); `weg` (DELETE) | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |

De regels vergelijken een kolom met een instelling die de code per transactie zet; zie [instellingen per transactie](instellingen-per-transactie.md). Drie tabellen in `public` gebruiken de functies van het schema `learning`: `vraag`, `feedback` en `dashboard_keuze`.

Migratie 502 breekt af als `dzt_uren` superuser is of BYPASSRLS heeft (`migraties/502-fit.sql:149-151`); `setup.mjs:46` maakt beide rollen met NOSUPERUSER en NOBYPASSRLS.
