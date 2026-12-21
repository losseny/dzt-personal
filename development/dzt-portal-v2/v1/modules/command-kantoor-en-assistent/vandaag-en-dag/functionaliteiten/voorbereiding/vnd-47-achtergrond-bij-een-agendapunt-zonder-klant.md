# VND-47 Achtergrond bij een agendapunt zonder klant

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een zakelijke afspraak of training van vandaag zonder bekende klant zoekt de code wat het is en welke organisatie: eerst in de eigen mail, dan op internet met alleen een neutrale zoekvraag, dan maakt een model er een voorbereidingsnotitie van.
- **Stand in v1:** aan, alleen met een model (de taak) (`dag/routes.mjs:618-632`).
- **Wie:** de eigenaar, via de ochtendronde ([VND-46](vnd-46-de-ochtendronde-van-meetingvoorbereidingen.md)).
- **Schermen:** geen; de notitie.
- **Routes, functie of taak:** in `POST /api/meetingvoorbereiding` (`dag/routes.mjs:620-632`); `zoekTermen` (`dag/agendapunt.mjs:26`), `gastDomeinen` (`dag/agendapunt.mjs:36`), `termDossier` (`dag/agendapunt.mjs:42`), `zoekVraag` (`dag/agendapunt.mjs:63`), `achtergrondPrompt` (`dag/agendapunt.mjs:75`), `keurAchtergrond` (`dag/agendapunt.mjs:89`), `achtergrondTekst` (`dag/agendapunt.mjs:99`).
- **Regels:**
  - Hooguit drie bijzondere woorden uit de titel, eerst wat tussen haakjes staat (`dag/agendapunt.mjs:25-26`).
  - Mail: gesprekken met die woorden of met de domeinen van de genodigden; nooit privé (`dag/agendapunt.mjs:7-8`).
  - Internet: de onderzoeker met alleen WebSearch krijgt alleen de zoekvraag; de eigenaar en het bedrijf staan als verboden woorden (`dag/agendapunt.mjs:10-11`, `server.mjs:1689`, namen niet overgenomen).
  - Zonder iets gevonden geen notitie (`dag/routes.mjs:623-624`).
- **Gegevens:** leest mail; schrijft `notitie`, `notitie_vraag`.
- **Toets:** `dag/toets-agendapunt.mjs:1`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dag/agendapunt.mjs` | `dag/agendapunt.mjs:26-103` |
