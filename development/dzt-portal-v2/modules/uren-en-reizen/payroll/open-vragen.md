# Payroll: open vragen

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Wie bepaalt wie per uur wordt betaald? Is de lijst in `PER_UUR` volledig (`payroll/payroll.mjs:25`)?
2. Moeten uren uit een week die niet is goedgekeurd in de payroll meetellen, of is de waarschuwing bij het zetten in Gmail genoeg
   (`payroll/payroll.mjs:169-172`, `payroll/payroll.mjs:267-268`)?
3. Wat gebeurt er met uren of ritten die na het voorstel van een maand nog worden geschreven over die periode (knelpunt 3)?
4. Wie besloot op 27 november 2026 dat bonnen niet meer in de payroll tellen? De code noemt geen naam (`payroll/payroll.mjs:15`).
5. Is een maandag die een feestdag is een probleem voor het zetten in Gmail (`payroll/payroll.mjs:225-229`)?

## Buiten de code

6. De stand van `payroll.gmail.auto` in productie.
7. Welke rijen `payroll_maand` en `payroll_overzicht` in productie staan met welke `gmail_auto`.
8. Of het voorstel van november 2026 er na de fout met de sleutel nog is gekomen (`payroll/payroll.mjs:207-208`).

## Niet onderzocht

9. `concepten.maak` en `concepten.bewaar` verder dan de regels die de bijlage bewaren (`mail/concepten.mjs:274-283`).
10. `kmBedrag` in `ritten.mjs` (de afronding).
11. Het scherm van de mailvoorstellen in `app.js` verder dan de tag (`app.js:4775`).
12. Hoe het register `elke` een fout van de taak vastlegt.
13. Of `mail/toets.mjs` het meenemen van een payroll-PDF toetst.
