# Datamodel: migraties 1500 tot en met 1599

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `1500-licentie-care-melding.sql` | 5 |  | `licentie` |  |  |  |  | ja | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `1505-mcp-factuur.sql` | 7 |  |  |  |  | 1 |  |  |  |
| `1506-codex-publicatie.sql` | 25 | `codex_publicatie` |  |  |  | 1 |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1510-werk-brug.sql` | 6 |  |  |  |  | 1 |  |  |  |
| `1520-uren-per-taak.sql` | 27 | `projectstap_uur` |  |  |  |  |  |  | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `1530-eigenaar-slot.sql` | 49 | `eigenaar_slot`, `eigenaar_passkey`, `eigenaar_herstelcode`, `eigenaar_ontgrendeling` |  |  |  |  |  | ja | [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |
| `1541-payroll-gmail.sql` | 13 |  | `payroll_maand`, `payroll_overzicht` |  |  | 1 |  | ja | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| `1550-verlof.sql` | 62 | `verlof` | `hr_medewerker`, `inbox` |  |  | 1 |  |  | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1560-techlead-rechten.sql` | 31 |  |  |  |  |  | 23 | ja |  |
| `1577-mail-zuinig.sql` | 39 | `mail_afzender_schaduw` | `mail_samenvatting`, `mail_weging` |  |  | 2 |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `1586-productdatabase.sql` | 156 | `prijsregel`, `prijsregel_historie`, `product_rol` | `product`, `product_prijs` | 2 | 2 |  |  |  | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `1587-leveranciers.sql` | 84 | `leverancier`, `leverancier_contact` |  |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
