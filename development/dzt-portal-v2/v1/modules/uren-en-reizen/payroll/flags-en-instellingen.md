# Payroll: flags en instellingen

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `payroll.gmail.auto` | Het vanzelf als concept in Gmail zetten op de 17e om 09:00 (PAY-12, PAY-13). Uit = de voorstellen blijven op de klik van de eigenaar | true | `migraties/1541-payroll-gmail.sql:11-13`, `payroll/payroll.mjs:223`, `payroll/payroll.mjs:243` |

De maandronde zelf (PAY-06) heeft geen flag (`server.mjs:2033-2035`). De inventaris noemt de flag "niet gevonden in code"
([inventaris/vlaggen.md](../../../inventaris/vlaggen.md)); de code leest hem via de constante `GMAIL_AUTO`.

## Vaste waarden in de code

| Naam | Waarde of betekenis | Vindplaats |
|---|---|---|
| `PAYROLL` | Het adres van het salarisbureau (adres niet overgenomen) | `payroll/payroll.mjs:24` |
| `PER_UUR` | De lijst van medewerkers die per uur worden betaald, als e-mailadressen (namen niet overgenomen) | `payroll/payroll.mjs:25` |
| `VANAF` | `'2026-11'`, de eerste verloningsmaand | `payroll/payroll.mjs:26` |
| `TRAINING` | Taaknamen `Training` en `Training TC1`: telt voor de helft | `payroll/payroll.mjs:28` |
| `SCHOOL` | Trainingsuur met `school` in de notitie: telt niet | `payroll/payroll.mjs:32` |
| `BON_STAND` | De tekst per stand van een bon | `payroll/payroll.mjs:33` |
| `ZONDER_TARIEF` | `eigen_auto`, `zaak_auto`, `anders`: km zonder tarief als signaal | `payroll/payroll.mjs:34` |
| De 17e | Begin van de nieuwe verloningsmaand en dag van het zetten in Gmail | `payroll/payroll.mjs:44`, `payroll/payroll.mjs:48`, `payroll/payroll.mjs:226` |
| 09:00 Amsterdam | Vroegste uur voor het zetten in Gmail | `payroll/payroll.mjs:247-248` |
| Weekend | Zaterdag de 17e wordt de 19e, zondag de 18e | `payroll/payroll.mjs:226-227` |
| Interval | `60 * 60e3` | `server.mjs:2033` |
| `BIJLAGE_MAX` | Grootste PDF in een concept (DZT Mail) | `mail/naar-gmail.mjs:23` |
| Lengte sleutel | Minstens 16 tekens (DZT Mail) | `mail/domain.mjs:40` |

## Instellingen elders

Het adres van het salarisbureau staat ook in de instelling `declaratie_bundel` van Declaraties, apart van `PAYROLL`
(`migraties/1321-declaratie-akkoord.sql:30`).

## Op het toestel

Niets: de module heeft geen scherm.
