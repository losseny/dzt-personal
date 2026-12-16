---
name: dossier-opruimen
description: Houd dzt-personal overzichtelijk. Gebruik dit als een bestand te lang is of over meerdere onderwerpen gaat, bij "splits dit bestand", "orden deze map", "waar hoort dit", "ik kan het niet vinden", bij het verplaatsen of hernoemen van bestanden, en als een nieuw plan een ouder plan vervangt. Verplaatst zonder tekst te verliezen en past alle links en de index aan.
---

# Dossier opruimen

Volg altijd `CLAUDE.md` §2 (indeling). Doel: in twee stappen bij het goede bestand, via `INDEX.md` en het hoofdbestand van de map.

## Wanneer splitsen

- Het bestand gaat over meer dan één onderwerp. Dit telt, niet de lengte alleen.
- Er staan meerdere plannen of standen onder elkaar waarvan er één geldt.
- Het logboek is langer dan de inhoud: naar `logboek.md`.

**Niet splitsen:** letterlijke bronnen (mail, tickets, WhatsApp) en korte dossiers.

## Hoe

1. **Niets is in gebruik:** kijk of een andere branch dezelfde bestanden wijzigt (`git branch --no-merged main`, dan
   `git diff --stat main...<branch>`). Zo ja: eerst die samenvoegen, of dat bestand overslaan en het melden.
2. **Maak een tabel** "onderwerp, nieuw bestand, §-nummers" en laat hem zien als het om meer dan één dossier gaat.
3. **Verplaats** met `git mv`. Bij splitsen: de tekst letterlijk overnemen, §-nummers behouden, en bovenaan één regel waar het vandaan
   komt.
4. **Het hoofdbestand** krijgt: stand, waarom het bestaat, de tabel "Waar staat wat" met de §-nummers, en de open acties.
5. **Links:** alle relatieve links naar en vanuit de verplaatste bestanden. In letterlijke bronnen alleen de links in de kop.
   Zoek ook op het oude pad in `.claude/skills/`, `CLAUDE.md` en `INDEX.md`.
6. **Controle op verlies:** elke regel van vóór het splitsen staat er daarna nog, links niet meegerekend. Daarna `CLAUDE.md` §10.
7. **`INDEX.md`** bijwerken, `python3 -I scripts/ticket-index.py` draaien, een logboekregel, en committen. Verplaatsen en inhoud wijzigen in aparte commits als dat kan.

Andere repo's (`~/Projects/roadmap`) verwijzen soms naar dzt-personal: zoek op `dzt-personal/<oud pad>` en meld wat je vindt; daar niets
wijzigen zonder akkoord.
