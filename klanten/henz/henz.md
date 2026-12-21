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
| HZ-03 | In productie nakijken wat er bij Henz staat (en of de wijziging van 23 november 2026 draait), daarna de RAM-drempel van Henz op **85%** zetten (besluit Dennie, 11 december 2026, [mail](mail/2026-12-11-drempels-neryx-reactie-dennie.md)). ~~Nog navragen: is 85% de grens voor oranje of rood, en wat wordt de andere?~~ **Besluit Losseny, 12 december 2026:** 85% oranje en 90% rood, alleen Henz; de standaard voor alle sites blijft staan tot de slimmere meldingen (voorstel Dennie, geen besluit). Antwoord aan Dennie: [concept-antwoord-dennie-ram-85.md](concept-antwoord-dennie-ram-85.md) | [onbekend]; geen termijn | Losseny | **uitgevoerd** op 21 december 2026 (site `henz` op 85/90, zie §5.5). Nog open: Dennie de oorzaak laten weten. Volgens de overdracht van 19 december 2026 is Mahir eigenaar van de Henz-tickets |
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

### 5.5 Uitgevoerd in productie, 21 december 2026

*Losseny voerde de opdrachten uit op de productieserver (`administrator@100.64.0.2`, container `live-db-1`); Claude
stelde ze op en las de uitvoer.*

**Gevonden** [gecontroleerd]:

- Migratie `079_site_metric_thresholds` is gedraaid (`alembic_version` = `079_site_metric_thresholds`) en de kolom
  `metric_thresholds` bestaat. Oorzaak 3 uit §5.3 valt af.
- Er zijn drie Henz-sites: `henz` (`9510fa72-f713-4a19-9f78-cfb669d12a82`), `Henz AI`
  (`ae7fc738-8a9f-44ea-8c22-9b0af5af44cd`) en `Henz Client` (`d6b09e92-0c19-4593-b0d9-4a9d990651ba`). Bij alle drie was
  `metric_thresholds` leeg. De 90/95 van november is dus nooit gezet of later verloren gegaan; welke van de twee: [onbekend].
- Eén site had wel een eigen drempel: `office-desktop` (`03de6062-f964-4e7a-92e9-ece39ec49a10`) met
  `{"ram": {"red": 101, "orange": 101}}`. Daarmee geeft die site nooit een RAM-melding. Wie dat instelde: waarschijnlijk Amine (gezegd door Losseny,
  21 december 2026: *"we weten al wie het heeft gedaan, was waarschijnlijk amine"*); wanneer: [onbekend].
  **Teruggezet naar de standaard** op 21 december 2026 (Losseny voerde uit; voorstel Claude), zie "office-desktop" hieronder.

**Opdrachten** (op de server):

```
docker exec live-db-1 psql -U supportplus -d supportplus -c "SELECT version_num FROM alembic_version;" -c "SELECT column_name FROM information_schema.columns WHERE table_name='sites' AND column_name='metric_thresholds';" -c "SELECT id, name, metric_thresholds FROM sites WHERE name ILIKE '%henz%';" -c "SELECT id, name, metric_thresholds FROM sites WHERE metric_thresholds IS NOT NULL AND metric_thresholds::text <> '{}';"
docker exec live-db-1 psql -U supportplus -d supportplus -c "UPDATE sites SET metric_thresholds = '{\"ram\": {\"orange\": 85, \"red\": 90}}'::jsonb WHERE id = '9510fa72-f713-4a19-9f78-cfb669d12a82' RETURNING id, name, metric_thresholds;"
```

**Uitkomst** [gecontroleerd]: `UPDATE 1`; `henz` staat op `{"ram": {"red": 90, "orange": 85}}`. `Henz AI` en `Henz Client`
staan nog op de standaard (75/90). Terugzetten: dezelfde UPDATE met `NULL` in plaats van de JSON.

**Waarom een directe update werkt:** bij elk bericht van de agent wordt de site opnieuw uit de database gelezen
(`server/routers/ingest.py:94`, geen cache); de API doet hetzelfde (`server/routers/sites.py:629`). Gelezen in neryx op
commit `c264a95` (20 december 2026). Of de volgende meting inderdaad geen oranje melding meer geeft onder 85%: nog niet gezien.

**office-desktop** (DZT-testmachine volgens `README.md:9` van neryx), 21 december 2026 [gecontroleerd]:

- Stand vooraf: actief (laatste meting 21 december 2026, 16:20 UTC), `alert_recipients` = alleen Losseny, tier
  `mission_critical` (wat die tier doet: niet nagekeken).
- Hoe meldingen lopen (code): oranje alleen naar `alert_recipients`; rood altijd ook naar support@, waar DZT Service er
  een ticket van maakt (`server/services/alert_engine.py:160` en `:676-678`).
- RAM in de 7 dagen ervoor: 4036 metingen, min 64,3%, gemiddeld 71,3%, max 79,1%; 153 metingen op of boven 75%, 0 op of
  boven 90%.
- Opdrachten:

```
docker exec live-db-1 psql -U supportplus -d supportplus -x -c "SELECT name, role, site_type, monitoring_mode, tier, alert_recipients, last_agent_ingest_at, collection_status, created_at FROM sites WHERE id = '03de6062-f964-4e7a-92e9-ece39ec49a10';"
docker exec live-db-1 psql -U supportplus -d supportplus -c "SELECT count(*) AS metingen, round(min(ram_pct)::numeric,1) AS min, round(avg(ram_pct)::numeric,1) AS gem, round(max(ram_pct)::numeric,1) AS max, count(*) FILTER (WHERE ram_pct >= 75) AS boven_75, count(*) FILTER (WHERE ram_pct >= 90) AS boven_90 FROM metric_snapshots WHERE site_id = '03de6062-f964-4e7a-92e9-ece39ec49a10' AND timestamp > now() - interval '7 days';"
docker exec live-db-1 psql -U supportplus -d supportplus -c "UPDATE sites SET metric_thresholds = NULL WHERE id = '03de6062-f964-4e7a-92e9-ece39ec49a10' RETURNING id, name, metric_thresholds;"
```

- **Stand nu: 85% oranje en 90% rood** (later op 21 december 2026). Aanleiding: om 16:45 UTC kreeg Losseny de mail
  "[ORANGE] office-desktop — RAM at 75.4%", een gevolg van het terugzetten naar de standaard. Opdracht: dezelfde UPDATE
  met `'{"ram": {"orange": 85, "red": 90}}'::jsonb`; uitkomst `UPDATE 1` [gecontroleerd].
- Eerdere uitkomst: `UPDATE 1`, `metric_thresholds` leeg; office-desktop viel toen onder de standaard (75/90). Terugzetten:
  dezelfde UPDATE met `'{"ram": {"orange": 101, "red": 101}}'::jsonb` in plaats van `NULL`.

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
- **21 december 2026** (Losseny voerde uit op productie; Claude stelde de opdrachten op en schreef): HZ-03 uitgevoerd, site `henz` op 85% oranje en 90% rood; gevonden dat de waarde van november nooit in productie stond, en dat `office-desktop` op 101/101 staat (§5.5).
- **21 december 2026** (Losseny vroeg: *"maak een concept mail aan jona en mahir met dennie in cc"*; Claude schreef): concept in Gmail in de RAM-thread, versie 2 na een correctie van Losseny ([concept](mail/2026-12-21-ram-drempel-henz-gezet-concept.md)). Niet verstuurd.
- **21 december 2026** (Losseny: *"laten we ook gelijk dan de office-desktop oplossen"*; Losseny voerde uit, Claude stelde op en schreef): office-desktop van 101/101 terug naar de standaard (§5.5); concept-mail bijgewerkt naar versie 3.
- **21 december 2026** (Claude, op verzoek van Losseny: *"oke verstuur"* en *"en zet ook comment bij de ticket zelf"*): mail versie 3 verstuurd aan Jona en Mahir, cc Dennie (bericht `1a2996c0f7af2c4a`); interne opmerking met oorzaak, aanpassing en opdrachten gezet bij SER-896 ("henz: ORANGE — RAM at 76.9%", de 13 RAM-meldingen van 8 tot en met 11 december 2026; op 16 december 2026 vanzelf gesloten), opmerking `4511`.
- **21 december 2026** (Claude, op verzoek van Losseny: *"ook 864"*): interne opmerking bij SER-864 voor Mahir (opmerking `4512`, Mahir gemeld): drempel 85/90 gezet, wijkt af van zijn voorstel 92% kritiek, verwijzing naar SER-896. Gevonden in SER-864: Mahir vroeg Losseny op 21 december 2026 (14:05 UTC) waarom hij bij Henz via Neryx niets kan opvragen terwijl de agent op CCTV-SERVER draait (taak SupportPlusAgent Running sinds 16 december 2026); RAM-nulmeting Mahir 74% van 31,8 GB. **Open:** die vraag over de agent beantwoorden.
- **21 december 2026** (Losseny heropende SER-896 om zichzelf toe te wijzen; Claude sloot het op zijn verzoek: *"je kan weer dicht maken"*): SER-896 op klaar, met afsluitende opmerking (Gedaan/Status/Kennisbank, opmerking `4515`) en oplossing; toegewezen aan Losseny.
- **21 december 2026** (Losseny voerde uit; voorstel Claude): office-desktop van de standaard naar 85/90, na een oranje melding bij 75,4% (§5.5). De verstuurde mail over de RAM-drempel noemt nog de standaard; bij SER-896 staat een aanvulling (opmerking `4518`).
