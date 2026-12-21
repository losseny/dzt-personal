# Opbouw: de database

> **Status:** besloten (Losseny, 21 december 2026: *"akkoord"* op het voorstel van Claude)
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [opbouw.md](opbouw.md), stap 5 van het plan van aanpak.

**Waarom dit bestand bestaat:** v2 krijgt een eigen datamodel ([../overgang.md](../overgang.md), besluit 1). De code template legt
vast hoe tabellen en migraties worden gemaakt.

## Het voorstel

| Keuze | Voorstel | Waar het vandaan komt |
|---|---|---|
| Database | PostgreSQL blijven gebruiken | V1 draait erop en de voorbeelden van Losseny ook (Npgsql) |
| Toegang | ~~Entity Framework Core~~ Eén bibliotheek voor de database bij NestJS; welke volgt uit de template van Losseny | [../techniekkeuze.md](../techniekkeuze.md) |
| Eén database, een schema per domein | `uren`, `klanten`, `werk`, ... | De grens tussen modules is dan ook in de database te zien |
| Migraties | Per wijziging een migratie met een weg terug | In v1 hebben de meeste migraties vanaf 1190 geen terugscript (knelpunt 1 van datamodel) |
| Eenheden | Geld in hele centen, tijd in hele minuten, datums zonder tijdzone waar het een dag is | Zo doet v1 het al (`CLAUDE.md` van het portaal, Opbouw) |
| Sleutels | Een vaste sleutel voor alles wat herkend moet worden, nooit een naam of een tekst | Thema "Herkennen op tekst, naam of plek in plaats van een vaste sleutel" (59 knelpunten) |
| Gegevens uit v1 | Per module een eigen stap die de gegevens één keer overzet, te herhalen en na te tellen | [../overgang.md](../overgang.md) |

## Twijfelgevallen

Besloten op 21 december 2026 (*"akkoord"*): bij elke vraag geldt wat Claude zou doen.

| # | Vraag | Besloten |
|---|---|---|
| 1 | Dezelfde PostgreSQL-server als v1, of een eigen? | Een eigen database op dezelfde server zolang het on-prem is; later te scheiden |
| 2 | Wat v2 tijdelijk uit v1 moet lezen (bijvoorbeeld klanten voor Uren): rechtstreeks uit de tabellen van v1, of via een kopie? | Alleen lezen via een eigen laag, zodat het later zonder v1 kan. Uit te werken bij de eerste module die het nodig heeft |
