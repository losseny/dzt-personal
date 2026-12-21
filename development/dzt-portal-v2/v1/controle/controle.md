# Controle van de modules

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/controle.py`.

Dit is een mechanische controle: tellen en zoeken. Hij zegt of iets genoemd wordt en of een vindplaats bestaat, niet of de beschrijving klopt.

Bestanden in `modules/`: 2648. Modules met bestanden: 55.

| Controle | Wat | Uitkomst |
|---|---|---|
| [opbouw.md](opbouw.md) | hoofdbestand en functionaliteiten per module; lange bestanden | 0 ontbreekt, 8 lang |
| [vindplaatsen.md](vindplaatsen.md) | elke `bestand:regel` wijst naar een bestaande regel | 69026 goed, 0 niet gevonden |
| [routes-zonder-module.md](routes-zonder-module.md) | elke route uit de code staat in een module | 749 van 749 |
| [tabellen-zonder-module.md](tabellen-zonder-module.md) | elke tabel uit de migraties staat in een module | 349 van 349 |
| [achtergrondtaken-zonder-module.md](achtergrondtaken-zonder-module.md) | elke achtergrondtaak staat in een module | 86 van 86 |
| [taal.md](taal.md) | komma voor "en", emoji's, e-mailadressen | 0 bevindingen |
| [verkeerd-ingedeeld.md](verkeerd-ingedeeld.md) | wat de schrijvers als verkeerd ingedeeld meldden | meldingen, geen besluiten |
| [indeling-nagelopen/](indeling-nagelopen/indeling-nagelopen.md) | de meldingen over de indeling nagelopen, per soort | besloten en doorgevoerd (Losseny, 21 december 2026) |
| [tweede-lezer/](tweede-lezer/tweede-lezer.md) | een tweede lezer: klopt de bewering bij een vindplaats (steekproef van 13 per domein) | met de hand ingevuld; zie het bestand |
