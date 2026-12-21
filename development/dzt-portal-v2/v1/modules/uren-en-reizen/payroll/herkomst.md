# Payroll: herkomst

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 16 november 2026 | Dennie | gevraagd | "concept klaarzetten naar payroll, zodat hij per maand gewoon uitbetaald krijgt", "payroll kan je uit de gmail halen", "10de van de maand met terugwerkende kracht van vorige maand" | `payroll/payroll.mjs:2-3` |
| 16 november 2026 | Dennie | besluit | "Trainingsuren die hij opschrijft, tellen voor een halve" | `payroll/payroll.mjs:3` |
| 16 november 2026 | Dennie | besluit | Op het advies kalendermaand een maand achteraf: "Ja doe maar A" | `payroll/payroll.mjs:4` |
| 16 november 2026 | Dennie | gevraagd | "dan ook een overzicht meteen naar hem (in pdf) in een ander concept" | `payroll/payroll.mjs:4`, `migraties/1172-payroll-overzicht.sql:1-2` |
| 16 november 2026 | Dennie | gevraagd | "reiskosten ook erbij, km uit zijn ritten", "en eventuele bonnen ook", "miss nog wel netter om een pdf te laten maken" | `payroll/payroll.mjs:5`, `migraties/1176-payroll-pdf.sql:1-2` |
| 16 november 2026 | Dennie | besluit | "dit hoeft niet door AI m kan een standaart workflow worden" | `payroll/payroll.mjs:5-6` |
| 16 november 2026 | `[onbekend]` | regel | Eén voorstel per maand in Command, vanaf de 10e; nooit vanzelf in Gmail | `migraties/1171-payroll.sql:1` |
| 20 november 2026 | Dennie | besluit | Periode van de 17e tot en met de 16e: "ik vind dat we tot de 20ste elke maand moeten kunnen uitbetalen of de 16de ... ipv 1.5 maand niks te geven", daarna "16 okt tot 16 nov etc" | `payroll/payroll.mjs:38-39`, `CLAUDE.md` (Uren naar payroll: periode van de 17e tot en met de 16e) |
| 20 november 2026 | Dennie | besluit | Schooldagen: "schooldagen zijn schooldagen"; gevraagd hoe ze tellen: "Niet uitbetalen" | `payroll/payroll.mjs:29-30`, `CLAUDE.md` (Uren naar payroll) |
| vanaf 20 november 2026 | `[onbekend]` | waarneming | De sleutel `payroll-2026-11` had 15 tekens; het voorstel aan het salarisbureau kwam daardoor niet, elk uur opnieuw. Datum van het herstel `[onbekend]` | `payroll/payroll.mjs:207-208` |
| 27 november 2026 | `[onbekend]` | besluit | Bonnen tellen niet meer mee in de payroll; ze gaan alleen via de declaratiebundel, zodat een medewerker ze niet twee keer krijgt | `payroll/payroll.mjs:15-16`, `CLAUDE.md` (Declaraties: akkoord tot € 75 en de bundel, Geen dubbele vergoeding) |
| 18 december 2026 | `[onbekend]` | waarneming | De opgave van december stond sinds de 16e alleen als voorstel in Command en ging niet op tijd weg | `payroll/payroll.mjs:216-217`, `CLAUDE.md` (Uren naar payroll, Vanzelf als concept in Gmail) |
| 18 december 2026 | Dennie | besluit | "doe dat dan wel als een automatische taak", "je mag hem ook in mijn concepten klaarzetten", op de uitwerking "Ja, bouwen"; de flag aan op zijn keuze | `payroll/payroll.mjs:217`, `migraties/1541-payroll-gmail.sql:1-2`, `migraties/1541-payroll-gmail.sql:12` |
