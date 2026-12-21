# PRJ-31 Vul aan met AI

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een klik laat het model extra taken per fase voorstellen, een bestellijst en open vragen aan de klant. De gekeurde voorstellen staan daarna open met Ja en Nee (PRJ-32); niets komt er vanzelf bij.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:1044`). Een denk-taak (AI).
- **Wie:** `werk.gebruiken`, nooit de agent (`werk/projecten.mjs:175`).
- **Schermen:** Werk, projectpagina, Meer, knop Vul aan met AI met het aantal pogingen dat vandaag nog over is (`aanvulKnop`, `werk/scherm.js:4380-4390`, `werk/scherm.js:2224`). Het scherm wacht hooguit 100 seconden (`werk/scherm.js:4385`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/aanvulling` (`werk/projecten.mjs:1043-1093`); prompt en keuring in `werk/aanvulling.mjs` (module Service volgens de indeling; zie [koppelingen](../../koppelingen.md)).
- **Regels:**
  - Per project na elkaar door een advisory lock (`werk/projecten.mjs:1045`); niet op een afgerond project (`werk/projecten.mjs:1050`).
  - Hooguit `AANVUL_PER_DAG` = 3 per project per dag, geteld in `audit_event` op de Nederlandse dag; ook een mislukte poging telt (`werk/aanvulling.mjs:15`, `werk/projecten.mjs:165-167`, `werk/projecten.mjs:1051`, `werk/projecten.mjs:1082-1085`).
  - Invoer: de offerte met akkoord of anders de nieuwste die niet afgewezen of vervallen is (regels, scope, contact, factuuradres, calculatie zonder prijzen), van de recente mailgesprekken met deze klant uit de eigen mailboxen van wie klikt het laatste bericht (hooguit 6), het dossier van klant en project (hooguit 30) en documenttitels (hooguit 15) (`werk/projecten.mjs:1052-1065`). Zonder offerte, mail of dossier 409 (`werk/projecten.mjs:1066`).
  - Klant, integrator, eindklanten, contact en de eerste regel van het factuuradres worden gemaskeerd; een fasenaam of stap die de klant noemt gaat gemaskeerd of niet mee (`werk/projecten.mjs:1069-1077`).
  - Wat al eens is voorgesteld (elke stand) komt niet terug (`werk/projecten.mjs:1074-1075`).
  - Het model is de Claude-CLI zonder gereedschap, model `sonnet`, 90 seconden, tenzij de server een ander meegeeft (`werk/projecten.mjs:258`, `server.mjs:1050`). Een fout geeft 200 met een melding (`werk/projecten.mjs:1080-1086`).
  - De keuring begrenst op 12 taken, 3 per fase, 20 bestelregels en 8 vragen (`werk/aanvulling.mjs:16`).
  - Audit `project.aanvulling` met tellingen (`werk/projecten.mjs:1091`).
- **Gegevens:** leest `project`, `klant`, `offerte`, `mail_messages`, `dossier_item`, `klant_document`, `projectfase`, `projectstap`, `projectvoorstel`, `audit_event`; schrijft `projectvoorstel`, `audit_event`.
- **Toets:** `werk/toets.mjs:563` (nep-model); `werk/toets-template.mjs` (uit mails).
- **Zekerheid:** `[gecontroleerd]`; `keurAanvulling` en `aanvulPrompt` zijn alleen in de kop gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/aanvulling'`, `AANVUL_VANDAAG`, `model` | `werk/projecten.mjs:1043`, `werk/projecten.mjs:166`, `werk/projecten.mjs:258` |
| `aanvulPrompt`, `keurAanvulling`, `invoerVan`, `verbodenVan`, `maskeer` | `werk/aanvulling.mjs` |
