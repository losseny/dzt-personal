# PRJ-46 Een projectnotitie schrijven en laten verwerken

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een korte notitie bij een project ("bij de wingstations willen ze …"). Een ronde laat het model de notitie lezen naast de documentatie van het project (apparaten zonder logins of wachtwoorden), de open taken en de fases en bewaart gekeurde voorstellen. Niets wordt vanzelf uitgevoerd (PRJ-47). De notitie blijft staan als log.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projectnotitie.mjs:124`). Een denk-taak (AI). De ronde draait alleen als `UREN_PG` niet gezet is (`server.mjs:2262`, `server.mjs:2300`).
- **Wie:** het team (`werk.gebruiken`) of een partner van het project, nooit de agent (`werk/projectnotitie.mjs:122-126`). Meetingnotities (met `notitie_id`) ziet alleen het team (`werk/projectnotitie.mjs:130-134`).
- **Schermen:** Werk, Documentatie van het project, blok Notitie, ingeklapt tot er een open notitie is (`notitieBlok`, `werk/scherm.js:3985-4079`, geplaatst in `werk/scherm.js:2386` en `werk/scherm.js:2448`). Het scherm ververst elke 4 seconden zolang er een notitie wacht of bezig is (`werk/scherm.js:4075`).
- **Routes, functie of taak:** `GET /api/projectnotities/:id` (`werk/projectnotitie.mjs:128-135`); `POST /api/projectnotities/:id` (`werk/projectnotitie.mjs:138-147`); achtergrondtaak `projectnotitie` (`server.mjs:2297-2304`); `notitieRonde` (`werk/projectnotitie.mjs:70-89`).
- **Regels:**
  - Tekst 1 tot 4000 tekens; hooguit 50 notities per persoon per dag, geteld op `ontvangen` (door de server gezet) (`werk/projectnotitie.mjs:140-142`, `migraties/1193-offline-ontvangen.sql:7-9`). `gemaakt` mag uit de wachtrij van een toestel komen (`werk/projectnotitie.mjs:136-137`, `werk/projectnotitie.mjs:143`).
  - Na de commit wekt de route de ronde (`wekNa`); daarnaast elke 2 minuten als vangnet; een ronde die er één deed wekt de volgende (`werk/projectnotitie.mjs:145`, `server.mjs:2298-2303`). Bij het starten gaan notities op `bezig` terug naar `wacht` (`server.mjs:2297`).
  - De ronde neemt de oudste wachtende notitie met `FOR UPDATE SKIP LOCKED` (`werk/projectnotitie.mjs:71-72`); het model is `vraagClaudeStroom` met 3 minuten (`server.mjs:2301`).
  - De keuring laat alleen voorstellen door die bij echte apparaten en open taken van het project horen, met vaste velden, standen en lengtes; hooguit 20 (`werk/projectnotitie.mjs:14-19`, `werk/projectnotitie.mjs:52-67`). Geen JSON of een fout: status `fout` met een code (`werk/projectnotitie.mjs:80-88`).
  - De lijst toont de laatste 20 (`werk/projectnotitie.mjs:134`). Audit `projectnotitie.nieuw` (`werk/projectnotitie.mjs:144`).
- **Gegevens:** schrijft `projectnotitie`, `audit_event`; leest `project`, `projectdoc`, `projectstap`, `projectfase`, `gebruiker`.
- **Toets:** `werk/toets-projectdoc.mjs:397-421`, `werk/toets-projectdoc.mjs:513-514`; `werk/toets-offline.mjs:17`; `werk/toets-partner.mjs:168`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitieRonde`, `notitiePrompt`, `keurVoorstellen`, `DOC_VELDEN` | `werk/projectnotitie.mjs:70`, `werk/projectnotitie.mjs:22`, `werk/projectnotitie.mjs:52`, `werk/projectnotitie.mjs:14` |
| `elke('projectnotitie', …)` | `server.mjs:2300` |
| `notitieBlok` | `werk/scherm.js:3985` |
