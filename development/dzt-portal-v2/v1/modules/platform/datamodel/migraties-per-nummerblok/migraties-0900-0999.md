# Datamodel: migraties 900 tot en met 999

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `901-denktank.sql` | 22 | `denktank` |  |  |  | 1 |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `941-financien.sql` | 87 | `finance.instelling`, `finance.begroting`, `finance.poort`, `finance.terugkerend`, `finance.historie_import`, `finance.historie` | `bank_import` |  |  | 1 |  |  | [DAT-20](../functionaliteiten/uren-en-geld/dat-20-schema-finance.md), [DAT-19](../functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) |
| `951-scherm.sql` | 25 | `gespreknotitie` | `gebruiker` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `961-learning.sql` | 189 | `learning.profiel`, `learning.stuk`, `learning.antwoord`, `learning.herhaal`, `learning.inlevering`, `learning.vraag`, `learning.week0`, `learning.onboarding` | `gebruiker`, `rol_permissie` | 4 |  | 1 | 1 |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md), [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |
| `971-idee.sql` | 25 | `idee_toestel`, `idee_opname` |  |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `981-productmedia.sql` | 15 | `product_media` |  |  |  |  |  |  | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `982-catalogus.sql` | 31 |  |  |  |  |  |  |  |  |
| `983-notion-producten.sql` | 25 |  | `mail_actie`, `mail_actie_beleid`, `offerte`, `product` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md), [DAT-23](../functionaliteiten/sales/dat-23-offertes.md), [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `984-learning-lead.sql` | 7 |  | `learning.profiel`, `learning.stuk` |  |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `985-offerte-soort.sql` | 3 |  | `offerte` |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `986-offerte-lang.sql` | 14 | `offerte_tekening` | `offerte` |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `991-stagiair-uren.sql` | 21 |  | `learning.profiel` | 1 |  |  | 1 |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `992-stage-keurder.sql` | 8 |  |  | 1 |  |  |  |  |  |
| `993-learning-extra.sql` | 36 | `learning.extra` |  |  |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `994-stage-vlag.sql` | 6 |  | `learning.profiel` | 1 |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `995-dagplan.sql` | 45 | `learning.dagtaak` |  | 1 |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `996-urenapp.sql` | 15 | `app_feedback` |  |  |  |  | 1 |  | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `997-learning-push.sql` | 21 | `learning.push_dag` | `push_toestel` |  |  | 2 |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md), [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `998-uren-herinnering.sql` | 23 | `uren_herinnering_dag` | `push_toestel`, `timer` |  |  | 2 |  |  | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md), [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `999-learning-extra-controle.sql` | 5 |  | `learning.extra` |  |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
