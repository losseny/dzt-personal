# Klant Henz: ruis in de monitoring (181 losse meldingen)

**Stand:** 3 december 2026 · **Bron:** B28 (verslag van het teamoverleg,
[../../intern/overleg/2026-12-03-verslag-teamoverleg.md](../../intern/overleg/2026-12-03-verslag-teamoverleg.md)), B02 (dzt-docs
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
| HZ-02 | Uitzoeken hoe de drempels (thresholds) van Neryx aangepast kunnen worden, na een ORANGE-melding "RAM at 76.6%" op 9 december 2026 ([mail](mail/2026-12-09-ram-drempel-neryx-dennie.md)) | [onbekend]; geen termijn genoemd | Losseny (gevraagd door Dennie, aan Losseny en Jona) | ~~open~~ uitgezocht in de code op 10 december 2026, zie §5. Nog open: in productie nakijken of de waarde voor Henz er staat, en ~~Dennie antwoorden~~ ~~het antwoord aan Dennie staat als concept in Gmail, verzending gepland op 11 december 2026 rond 07:59; nog niet verstuurd~~ **verstuurd** op 11 december 2026, 08:06 ([tekst](mail/2026-12-11-antwoord-drempels-neryx-concept.md)); **Dennie antwoordde** om 08:51: Henz voor nu op 85% ([mail](mail/2026-12-11-drempels-neryx-reactie-dennie.md)). Zie HZ-03 |
| HZ-03 | In productie nakijken wat er bij Henz staat (en of de wijziging van 23 november 2026 draait), daarna de RAM-drempel van Henz op **85%** zetten (besluit Dennie, 11 december 2026, [mail](mail/2026-12-11-drempels-neryx-reactie-dennie.md)). ~~Nog navragen: is 85% de grens voor oranje of rood, en wat wordt de andere?~~ **Besluit Losseny, 12 december 2026:** 85% oranje en 90% rood, alleen Henz; de standaard voor alle sites blijft staan tot de slimmere meldingen (voorstel Dennie, geen besluit). Antwoord aan Dennie: [concept-antwoord-dennie-ram-85.md](concept-antwoord-dennie-ram-85.md) | [onbekend]; geen termijn | Losseny | open |
| HZ-01 | Controle van de monitoring bij Henz inplannen (agent-parameters, restricties, ruis) | "niet per se deze week" (B28) | [onbekend]; "iemand" (B28) | open |

## 5. Drempels van Neryx: hoe ze werken en hoe je ze aanpast (HZ-02)

*Gevonden door Claude op 10 december 2026, op verzoek van Losseny ("ja zoek de drempels op"). Gelezen in de code van
neryx op commit `c4df0cb` (27 november 2026). **Alleen de code gelezen; niet gekeken in de database van productie en
niets getest.***

### 5.1 De standaardwaarden

`server/services/severity.py`, regel 1 tot en met 5. Gelden voor elke site zonder eigen instelling.

| Meting | Oranje | Rood |
|---|---|---|
| CPU | vanaf 70% | vanaf 90% |
| RAM | vanaf 75% | vanaf 90% |
| Vrije schijfruimte | onder 20% | onder 10% |

De melding van 9 december 2026 (RAM 76,6%, oranje) past precies bij de standaard van 75%.

### 5.2 Aanpassen per site

Dit bestaat al sinds commit `7b3530d` (23 november 2026, Amine via Claude: "Per-site metric thresholds; Henz RAM
90/95"), gemaakt op het verzoek van Dennie van 19 november 2026.

- **Waar:** het veld `metric_thresholds` van een site (`server/models/site.py:134`, migratie `079`).
- **Hoe:** `PATCH /api/sites/{id}` met bijvoorbeeld `{"metric_thresholds": {"ram": {"orange": 90, "red": 95}}}`
  (`server/routers/sites.py:586` en `:628`). Met `{}` gaat de site terug naar de standaard.
- **Wie mag het:** de rollen admin en technician (`server/routers/sites.py`, `update_site`).
- **Welke metingen:** alleen `cpu`, `ram` en `disk_free_pct`, elk met `orange` en `red`.
- **Een scherm ervoor is er niet:** in het dashboard en de app komt het veld niet voor (gezocht in `dashboard/` en
  `app/`). Het kan alleen met een aanroep van de API.
- Beschreven in `docs/ARCHITECTURE.md`, regel 232.

### 5.3 Waarom de melding toch kwam

De documentatie zegt dat Henz op 90/95 staat, en toch kwam er een oranje melding bij 76,6%. Wat de code laat zien:

- **De migratie voegt alleen de kolom toe.** Migratie `079` zet geen waarde voor Henz. De waarde moet per site apart
  worden gezet met de aanroep hierboven. Of dat ooit in productie is gedaan: **[onbekend]**.
- De melding gedraagt zich alsof er voor Henz geen eigen waarde staat.

Drie mogelijke oorzaken, geen ervan nagegaan (inschatting Claude, 10 december 2026):

1. de waarde is voor Henz nooit gezet in productie;
2. de waarde is gezet en later verloren gegaan (bijvoorbeeld bij het terugzetten van een back-up);
3. de versie met deze wijziging draait niet in productie.

**Te controleren in productie:** staat `metric_thresholds` bij de site Henz gevuld, en is migratie `079` gedraaid?

### 5.4 Wat er nog meer speelt

- **De gezondheidsscore gebruikt eigen, vaste grenzen** (`server/services/health_score.py:187`: RAM 70 en 90). De
  instelling per site verandert de meldingen, niet de score. Henz verliest dus punten op RAM, ook met 90/95.
- **Een derde plek met vaste grenzen** staat in `server/routers/debug.py:118` (RAM 70 en 90).
- De tekst van de mail ("Restart Milestone services to release memory") past niet bij een server die bewust rond 83%
  draait (dzt-docs, zie §2).

## Logboek

- **3 december 2026** (Losseny leverde B28 aan; Claude verwerkte): eerste versie.
- **8 en 9 december 2026** (Claude, op verzoek van Losseny): TeamViewer bij Henz bijgewerkt voor het lek TV-2026-1017
  (SER-883, klaar op 8 december 2026); vervolgvraag van Gert-Jan Lesscher over een cameraserver in Borne beantwoord op
  9 december 2026. Alles in [../../intern/teamviewer/teamviewer.md](../../intern/teamviewer/teamviewer.md).
- **10 december 2026** (mail van Dennie, 9 december 2026, verwerkt door Claude): actie HZ-02, drempels van Neryx aanpassen.
- **10 december 2026** (Losseny vroeg: *"ja zoek de drempels op en leg beide mails vast"*; Claude schreef): §5, hoe de drempels van Neryx werken en per site worden aangepast, en waarom de melding van 9 december 2026 toch kwam. De twee mails stonden al vast (commit `579f23e`); niets dubbel opgeslagen.
- **10 december 2026** (Losseny vroeg: *"schrijf een antwoord aan dennie over de drempels"*, daarna *"ja zet het als concept in gmail dat 8 uur morgen automatisch verstuurd mag worden"* en *"leg dit vast in dzt personal"*; Claude schreef): het antwoord aan Dennie als concept in Gmail, met Jona in cc, en de verzending ingepland op 11 december 2026 rond 07:59 via een taak in de sessie van Claude ([concept](mail/2026-12-11-antwoord-drempels-neryx-concept.md)). Nog niet verstuurd.
- **11 december 2026** (opgehaald door Claude op verzoek van Losseny): het antwoord aan Dennie is om 08:06 verstuurd; Dennie antwoordde om 08:51 (Henz voor nu op 85%, idee voor slimmere meldingen). HZ-02 bijgewerkt, HZ-03 toegevoegd.
- **12 december 2026** (besluit Losseny; Claude schreef): HZ-03 ingevuld met 85% oranje en 90% rood, alleen Henz; concept-antwoord aan Dennie.
- **12 december 2026** (Claude, op verzoek van Losseny): antwoord aan Dennie over 85/90 verstuurd, bericht `1a26acf38d74cd8f`. Volgende stap: HZ-03 uitvoeren (eerst kijken in productie).
- **15 december 2026** (opgehaald door Claude): Gert-Jan meldt dat TeamViewer bij iedereen is bijgewerkt (Borne) ([mail](mail/2026-12-14-teamviewer-borne-gelukt-gert-jan.md)). Nieuw: .NET-lek (SER-902), Dennie doet Henz zelf ([mail](../../intern/beveiliging/mail/2026-12-15-dotnet-framework-cve-2026-142748-dennie.md)).
