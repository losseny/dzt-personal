# PAY-02 Wie in de payroll meetelt

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alleen medewerkers die per gewerkt uur worden betaald komen in de payroll. Wie dat zijn, staat als lijst van e-mailadressen
  in de code.
- **Stand in v1:** aan (`payroll/payroll.mjs:25`).
- **Wie:** de medewerkers in `PER_UUR` (namen niet overgenomen).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de constante `PER_UUR` (`payroll/payroll.mjs:25`), gebruikt in `payrollRonde`
  (`payroll/payroll.mjs:169-172`) en in `naarGmail` (`payroll/payroll.mjs:255`).
- **Regels:**
  - Iemand toevoegen is een regel in de code; het commentaar zegt dat zelf (`payroll/payroll.mjs:25`).
  - De vergelijking is op het e-mailadres in kleine letters en alleen voor een actieve gebruiker (`lower(g.email) = ANY($1) AND
    g.actief`, `payroll/payroll.mjs:172`).
  - Staat er niemand actief in de lijst, dan stopt de ronde met `niemand` (`payroll/payroll.mjs:173`).
  - Een medewerker zonder uren in de periode telt toch mee: hij staat in de mail met "geen uren geschreven"
    (`payroll/payroll.mjs:83`) en krijgt ook een eigen voorstel; de lus over de medewerkers controleert geen aantal uren
    (`payroll/payroll.mjs:186-201`).
- **Gegevens:** leest `gebruiker`.
- **Toets:** `payroll/payroll.mjs:355`, `declaraties/toets.mjs:169-171` (een medewerker zonder uren).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `PER_UUR` | `payroll/payroll.mjs:25` |
| De selectie van medewerkers | `payroll/payroll.mjs:169-173` |
