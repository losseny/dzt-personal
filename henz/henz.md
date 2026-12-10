# Klant Henz: ruis in de monitoring (181 losse meldingen)

**Stand:** 3 december 2026 · **Bron:** B28 (verslag van het teamoverleg,
[../../bronnen/2026-12-03-verslag-teamoverleg.md](../overleg/2026-12-03-verslag-teamoverleg.md)), B02 (dzt-docs
`f25b58c`, `src/content/docs/klanten/henz.md`). · **Opgesteld door:** Claude, op verzoek van Losseny (3 december 2026).

**Waarom dit bestand bestaat:** in het teamoverleg kwam naar voren dat bij deze klant zoveel losse meldingen binnenkomen
dat echte problemen wegvallen in de ruis. Iemand moet een controle inplannen. Het systeemdossier zelf staat in dzt-docs
(eigenaar Jona); hier staat alleen het punt uit het overleg.

**Naam:** B28 schrijft "Hens". *Waarschijnlijk* is Henz B.V. bedoeld, de klant met het dossier `klanten/henz.md` in
dzt-docs. Niet bevestigd.

**WBSO:** een controle en het afstellen van de monitoring zijn beheer; telt niet (Regeling art. 2 onder s). Het
onderliggende probleem (alertruis in Neryx v1) staat als B7 in de inventaris en is al getoetst als functionaliteit
([../../wbso/kandidaten.md](/Users/losseny/Projects/roadmap/wbso/kandidaten.md), "De overige problemen"). *Inschatting* Claude, 3 december 2026.

## 1. Wat er gezegd is

*Bron:* B28, onderdeel "Kennisbank en monitoring". Wie het zei: [onbekend].

- Er komen **181 losse monitoring-meldingen** binnen, vooral van **NeoX24**.
- *Waarschijnlijk* (zo staat het in B28) staan de **agent-parameters** raar en zijn er **geen restricties**.
- Alles lijkt te draaien, maar **echte problemen vallen weg in de ruis**.
- Iemand moet een **controle** inplannen, niet per se deze week.

## 2. Wat Claude ernaast vond (3 december 2026)

| Wat | Bron | Zekerheid |
|---|---|---|
| "NeoX24" komt nergens voor in neryx, dzt-docs of deze roadmap; wat het is (een server, apparaat of camera): onbekend | grep in `~/Projects/neryx` en `~/Projects/dzt-docs`, 3 december 2026 | [onbekend] |
| Voor Henz zijn in Neryx de RAM-drempels al aangepast (oranje vanaf 90%, rood vanaf 95%), op verzoek van Dennie op 19 november 2026, omdat de server bewust rond 83% draait | dzt-docs `klanten/henz.md`, tabel "Overzicht", regel "Neryx-drempel RAM" | [gecontroleerd] in het dossier; niet in de database van Neryx |
| In Neryx v1 is het beperken van alertruis gebouwd, maar in het geheugen: na een herstart wordt opnieuw gemaild | [../neryx-v1-technische-problemen.md](/Users/losseny/Projects/roadmap/internal/neryx-v1-technische-problemen.md), B7 | uit de inventaris (B19) |
| Bij Henz loopt een LPR-probleem (SER-323): camera 82 meldt 1 tot 2 keer per dag `Engine has terminated` | dzt-docs `klanten/henz.md`, tabel "Systeem" | [gecontroleerd] in het dossier, stand 24 november 2026 |

*Of* de 181 meldingen uit Neryx komen, en of ze met de punten hierboven te maken hebben: [onbekend]. "De agent" in B28 is
*waarschijnlijk* de agent van Neryx.

## 3. Vragen

| # | Vraag | Aan wie |
|---|---|---|
| H-1 | Is "Hens" Henz B.V.? | Losseny of Dennie |
| H-2 | Wat is NeoX24, en uit welk systeem komen de 181 meldingen (Neryx, Milestone, iets anders)? Over welke periode? | Jona (eigenaar dossier) |
| H-3 | Wie plant de controle in, en wanneer? | Dennie |

## 4. Acties

| Id | Actie | Wanneer | Eigenaar | Stand |
|---|---|---|---|---|
| HZ-02 | Uitzoeken hoe de drempels (thresholds) van Neryx aangepast kunnen worden, na een ORANGE-melding "RAM at 76.6%" op 9 december 2026 ([mail](mail/2026-12-09-ram-drempel-neryx-dennie.md)) | [onbekend]; geen termijn genoemd | Losseny (gevraagd door Dennie, aan Losseny en Jona) | open |
| HZ-01 | Controle van de monitoring bij Henz inplannen (agent-parameters, restricties, ruis) | "niet per se deze week" (B28) | [onbekend]; "iemand" (B28) | open |

## Logboek

- **3 december 2026** (Losseny leverde B28 aan; Claude verwerkte): eerste versie.
- **8 en 9 december 2026** (Claude, op verzoek van Losseny): TeamViewer bij Henz bijgewerkt voor het lek TV-2026-1017
  (SER-883, klaar op 8 december 2026); vervolgvraag van Gert-Jan Lesscher over een cameraserver in Borne beantwoord op
  9 december 2026. Alles in [../intern/teamviewer-tv-2026-1017.md](../intern/teamviewer-tv-2026-1017.md).
- **10 december 2026** (mail van Dennie, 9 december 2026, verwerkt door Claude): actie HZ-02, drempels van Neryx aanpassen.
