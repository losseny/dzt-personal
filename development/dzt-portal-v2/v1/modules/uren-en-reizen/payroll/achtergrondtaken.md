# Payroll: achtergrondtaken

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md) en `achtergrond.mjs:47`.

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `payroll` | regel | `60 * 60e3` | Eerst `payrollRonde`: vanaf de 17e de voorstellen van de verloningsmaand maken als ze er nog niet zijn (PAY-06). Daarna `naarGmail`: op de 17e vanaf 09:00 (weekend: maandag) de voorstellen één keer als concept in Gmail, met de waarschuwing bij open weken (PAY-12, PAY-13). Logt `payroll` en `payroll_gmail` (PAY-14) | `server.mjs:2033-2040`, `payroll/payroll.mjs:161-213`, `payroll/payroll.mjs:242-277` |

- De taak loopt via het register `elke` (`server.mjs:1740-1743`): nooit twee rondes van dezelfde taak tegelijk (`achtergrond.mjs:147`).
- De taak staat niet in `CLAIMT_PERIODE` en pauzeert dus niet als de AI-route uit staat (`achtergrond.mjs:60`, `achtergrond.mjs:148`).
- De taak staat niet binnen het blok `if (!process.env.UREN_PG)` dat bij een proefcluster niet draait (`server.mjs:2033`,
  `server.mjs:2261-2262`). Of de server bij een proefcluster wel echte Gmail-concepten zou maken, is niet onderzocht `[onbekend]`.
