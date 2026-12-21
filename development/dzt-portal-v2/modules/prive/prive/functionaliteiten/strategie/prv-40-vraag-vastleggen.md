# PRV-40 Strategie: een vraag vastleggen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een nieuwe strategische vraag opslaan met context, thema's, het advies per adviseur, synthese, eerste stap, eventueel het
  besluit en een koppeling aan een kans, klant of project. Het advies komt uit het gesprek van de eigenaar met Claude; de server
  bewaart het alleen. Geen model.
- **Stand in v1:** aan; geen flag. Geen knop op het scherm: in de praktijk via de tool `strategie_vastleggen` (PRV-42).
- **Wie:** de eigenaar.
- **Schermen:** geen; het resultaat staat op `/portaal#strategie` (PRV-39).
- **Routes, functie of taak:** `POST /api/strategie` (`strategie/routes.mjs:44-61`); `keurVraag` (`strategie/kern.mjs:24-49`),
  `besluitKlopt` (`strategie/kern.mjs:52`).
- **Regels:**
  - Onbekende velden worden geweigerd (`strategie/kern.mjs:26-28`).
  - Vraag 3 tot 1000 tekens; context, synthese en besluit hooguit 10000; eerste stap hooguit 2000; hooguit tien thema's van 60 tekens;
    hooguit twintig adviezen, elk met een adviseur tot 80 tekens en een tekst tot 3000 (`strategie/kern.mjs:30-43`).
  - Zonder status wordt het `besloten` als er een besluit is, anders `open` (`strategie/routes.mjs:47`); `besloten` en `herzien` vragen
    een besluit (`strategie/routes.mjs:48`, `migraties/1297-strategie.sql:45`).
  - Een `opdracht_id` (uuid) maakt het idempotent: dezelfde nog eens geeft de bestaande vraag met `al: true` (`strategie/routes.mjs:49-52`,
    `migraties/1297-strategie.sql:41`).
  - Een gekoppelde kans, klant of project moet bestaan (`strategie/routes.mjs:22-26`, `strategie/routes.mjs:53`).
  - Zonder datum: vandaag in Amsterdam (`strategie/routes.mjs:21`, `strategie/routes.mjs:56`).
  - Audit `strategie.nieuw` met alleen de status, nooit de inhoud (`strategie/routes.mjs:9`, `strategie/routes.mjs:59`).
- **Gegevens:** schrijft `strategie_vraag`; leest `deal`, `klant`, `project`.
- **Toets:** `strategie/toets.mjs:8`, `strategie/toets.mjs:81`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/strategie'` | `strategie/routes.mjs:44` |
| `keurVraag`, `besluitKlopt` | `strategie/kern.mjs:24`, `52` |
| `koppelingBestaat` | `strategie/routes.mjs:22` |
