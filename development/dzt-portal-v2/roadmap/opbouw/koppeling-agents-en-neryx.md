# Opbouw: de koppeling voor agents en Neryx

> **Status:** besloten (Losseny, 21 december 2026: *"akkoord"* op het voorstel van Claude)
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [opbouw.md](opbouw.md), stap 5 van het plan van aanpak.

**Waarom dit bestand bestaat:** eis 7 zegt dat v2 een koppeling voor agents krijgt met rechten per rol; de eisen 5 en 6 gaan over
Neryx ([../eisen.md](../eisen.md)). De template moet er een plek voor hebben.

## Het voorstel

| Keuze | Voorstel | Waar het vandaan komt |
|---|---|---|
| Eén API voor mens en systeem | Een agent of een Neryx-box gebruikt dezelfde API als de schermen, met dezelfde rechten | In v1 zijn de tools voor Claude een dunne laag over de API (`mcp-tools.mjs`); dat werkt |
| Een agent is een gebruiker met een rol | admin, team of klant, met de grens tussen de drie in de laag voor rechten | [../assistent.md](../assistent.md), Besluiten |
| Tools voor een agent | Een dunne laag die de API aanbiedt als tools; welke agent (Hermes, Claude) is daarmee te vervangen | [../assistent.md](../assistent.md), advies punt 3 |
| Neryx | Een sleutel per box, met alleen de rechten die een box nodig heeft | Eis 6; zo werkt het in v1 (PDO-46) |
| Meldingen van Neryx | Een eigen ingang in de API in plaats van een mail die wordt herkend aan het onderwerp | In v1 komen meldingen als mail binnen (SVC-35); hoe het in v2 moet is nog open ([../doel.md](../doel.md), open vraag 1) |

## Twijfelgevallen

Besloten op 21 december 2026 (*"akkoord"*): bij elke vraag geldt wat Claude zou doen.

| # | Vraag | Besloten |
|---|---|---|
| 1 | Zit de laag met tools voor een agent al in de template, of komt hij bij de eerste feature die hem nodig heeft? | De plek in de template, de inhoud later |
| 2 | Hoe meldingen van Neryx binnenkomen hangt af van de ontleding van Neryx. Wachten we daarop? | Ja; de plek in de API reserveren, de vorm bepalen na het ontleden van Neryx |
