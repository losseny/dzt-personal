# Datamodel: migraties 600 tot en met 699

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `600-mail-planblok-beleid.sql` | 8 |  | `mail_actie_beleid` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `601-rit-betaalwijzen.sql` | 13 |  | `rit` |  |  |  |  |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `602-verbouwing.sql` | 61 | `personal_verbouwing.woning`, `personal_verbouwing.stap`, `personal_verbouwing.taak` |  |  |  | 1 |  |  | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `603-offerte-import.sql` | 13 |  | `offerte`, `offerte_versie` |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `604-offerte-import-verwijderen.sql` | 44 |  |  | 2 |  |  |  |  |  |
| `605-groei.sql` | 74 | `personal_groei.roadmap`, `personal_groei.fase`, `personal_groei.stap`, `personal_groei.afvink` |  |  |  | 1 |  |  | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `606-offertewijziging.sql` | 18 |  | `kantoor_gemeld`, `mail_actie`, `mail_actie_beleid` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `607-groei-leren.sql` | 76 | `personal_groei.leer_boek`, `personal_groei.leer_stuk`, `personal_groei.leer_herhaal` |  |  |  | 1 |  |  | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `608-groei-antwoord.sql` | 4 |  | `personal_groei.stap` |  |  |  |  |  | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `609-groei-leren-vraag.sql` | 23 | `personal_groei.leer_vraag` |  |  |  |  |  |  | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `616-board-tips.sql` | 31 | `board_tip` |  |  |  | 1 |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
