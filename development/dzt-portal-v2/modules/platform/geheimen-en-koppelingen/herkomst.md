# Geheimen en koppelingen: herkomst

**Module:** [Geheimen en koppelingen](geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 30 september (jaar staat er niet) | `[onbekend]` | waarneming | Bij een koude start waren de geheimen onleesbaar omdat de taak met S4U draaide; daarom LogonType Password | `geheimen.mjs:5-6` |
| 9 oktober (jaar staat er niet) | `[onbekend]` | waarneming | Gemeten: de geheimen van een ander project staan in de echte map `AppData` en niet in de gevirtualiseerde map van een app-shell | `geheimen.mjs:7-9` |
| 12 oktober 2026 | `[onbekend]` | waarneming | `geheimen.mjs` is een kopie van de store van een ander project, met dezelfde map en hetzelfde bestandsformaat als de store van het Command Center | `geheimen.mjs:1-2` |
| `[onbekend]` (de datum staat niet in de gelezen regels) | `[onbekend]` | gevraagd | Voorstel in de opdracht van fase 0B: Notion-id's alleen met de hand koppelen; een automatische sync is een apart besluit | `docs/fase-0b-opdracht.md:74` |
| 12 oktober 2026 | Dennie | besluit | "waarom met de hand?", waarna gekozen is voor automatisch koppelen met een eigen leessleutel voor Notion | `docs/oplevering-0b.md:7`; `koppeling.mjs:5` |
| 12 oktober 2026 | Dennie | besluit | De back-up buiten de machine gaat naar Google Drive: "drive" | `docs/oplevering-0b.md:6`; `drive.mjs:2` |
| `[onbekend]` | `[onbekend]` | regel | Een naam is geen sleutel: automatisch alleen bij een unieke naam aan beide kanten | `koppeling.mjs:9-10`; `migraties/006-koppelingen-en-flags.sql:12` |
| 14 oktober (jaar staat er niet) | `[onbekend]` | waarneming | Ontsleutelen via PowerShell kostte ongeveer 2,4 seconden per aanroep van de agenda; daarom het token in het geheugen | `drive.mjs:59` |
| 15 november 2026 | `[onbekend]` | besluit | De kansen voor een offerte komen uit DZT en niet meer uit Notion | `koppeling.mjs:159`; `toets.mjs:1495` |
| 17 november 2026 | Dennie | besluit | "10. Ja en ruimere lees": een eigen toestemming om Drive te lezen voor de kopie van projectdocumenten | `sleutel-drive-lezen.mjs:1` |
| 18 november 2026 | `[onbekend]` | besluit | Klanten en Projecten komen uit PostgreSQL met de vlag `crm.postgres`; de naam notion in bron, tabellen en routes blijft | `koppeling.mjs:2-3`; `CLAUDE.md` (Klanten, contacten, projecten en contracten in PostgreSQL) |
| 18 november 2026 | Dennie | gezegd | "elke 4 uur op een effectieve manier": een back-up elke 4 uur, met de bewaarregel van 48 uur en 30 dagen | `CLAUDE.md` (Dienst, back-ups en Claude), regels 175-179; `drive.mjs:149`, `drive.mjs:157` |
| 20 november 2026 | `[onbekend]` | besluit | De code gaat als kopie mee naar Drive; 14 dagen blijven | `drive.mjs:187` |
| 25 november 2026 | `[onbekend]` | waarneming | Een back-up van ongeveer 400 MB in één buffer liet de server crashen; daarna de upload in stukjes van schijf | `drive.mjs:112-113` |
| 30 november 2026 | Dennie | gezegd | "Hoezo mag je dat niet. Van mij wel": een eigen toestemming met de scope `drive` voor het AMEX-overzicht | `sleutel-drive-amex.mjs:1` |
| 1 december 2026 | `[onbekend]` | besluit | `lijstMetPad` voor de marketingvideo's, alleen lezen | `drive.mjs:133` |
| 3 december 2026 | `[onbekend]` | waarneming | Eén mislukte `PATCH` liet de rest van het opruimen staan; daarna elk bestand proberen. Ook: herhalen bij een tijdelijke fout en de back-up als stream ophalen | `drive.mjs:78`, `drive.mjs:180`, `drive.mjs:197-198` |
| 4 december 2026 | `[onbekend]` | besluit | `zorgVoorMap` kan een submap maken (`ouder`) | `drive.mjs:91` |
| 10 december 2026 | `[onbekend]` | besluit | Een eigen toestemming met de scope `drive` voor de documentatiemap per project | `sleutel-drive-docmap.mjs:1` |
