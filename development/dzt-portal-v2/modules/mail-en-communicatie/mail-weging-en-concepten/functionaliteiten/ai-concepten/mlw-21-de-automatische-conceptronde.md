# MLW-21 De automatische conceptronde: een antwoordvoorstel

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na de weging schrijft het model hooguit één antwoordconcept per ronde voor een vraag van een bekende relatie. Het concept is een voorstel: het staat alleen in DZT (de stapel) en gaat pas op de klik van de gebruiker naar Gmail.
- **Stand in v1:** achter de flag `mail.concepten` (beginwaarde false, `migraties/114-mail-ai-concepten.sql:15-16`; `mail/concepten-ai.mjs:194`). Deze ronde roept Gmail nooit aan, ook niet met de flag aan (`mail/concepten-ai.mjs:188-192`, `mail/concepten-ai.mjs:253-254`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; het concept komt op naam van wie de Gmail-koppeling van de mailbox maakte en daar `editor` is (`mail/concepten-ai.mjs:201-205`).
- **Schermen:** het voorstel staat in de stapel (MLW-29, MLW-44, MLW-45).
- **Routes, functie of taak:** `conceptRonde` (`mail/concepten-ai.mjs:193-258`) in de taak `mail-weging` (`server.mjs:1911-1912`); `schrijf` (`mail/concepten-ai.mjs:275-333`). Meten met het beheerscript `npm run concept-meting [-- dagen]` (`package.json:43`, `scripts/concept-meting.mjs:1-18`).
- **Regels:**
  - Hooguit `DAG_MAX` (50) per dag (`mail/concepten-ai.mjs:22`, `mail/concepten-ai.mjs:196`).
  - Kandidaat: inkomend in de Inbox van de laatste `DAGEN` (7) dagen of vergeten mail (`mail/concepten-ai.mjs:22`, `mail/concepten-ai.mjs:207-211`); poort bekende relatie of eigen eerder bericht (`mail/concepten-ai.mjs:212`); bak todo en niet op Klaar (`mail/concepten-ai.mjs:213`); geen open concept, geen eerdere poging voor deze versie, geen opdracht bezig (`mail/concepten-ai.mjs:214-216`); niet privé (`mail/concepten-ai.mjs:220`); niet al aan de afzender geantwoord (`mail/concepten-ai.mjs:222-224`); een open antwoord- of afspraakitem of een gekeurde vraag (`mail/concepten-ai.mjs:227-229`).
  - Voorrang: sales of een offerte in het onderwerp, dan een gesprek met een antwoorditem, dan het nieuwste (`mail/concepten-ai.mjs:232-234`).
  - In de code daarna: niet voor hem, privé volgens de vaste toets of een uitnodiging zonder dag: één poging `geen_concept` met een reden, zonder model; tot tien zulke gesprekken per ronde (`mail/concepten-ai.mjs:197-199`, `mail/concepten-ai.mjs:236-247`).
  - Eén tegelijk per gesprek met de opdrachten op verzoek (`mail/concepten-ai.mjs:248-252`, `mail/concepten-ai.mjs:346`).
  - Het model is Sonnet met een tijdslimiet van 5 minuten (`mail/concepten-ai.mjs:193`). De keuring staat in MLW-26.
  - Het concept krijgt `voorstel = 'antwoord'` (`mail/concepten-ai.mjs:254`).
  - De meting (`scripts/concept-meting.mjs`), alleen lezen, met de gewone databaserol (`scripts/concept-meting.mjs:1`, `scripts/concept-meting.mjs:6`, `db.mjs:16-17`):
    - Periode: het aantal dagen uit het eerste argument, standaard 14, begrensd tot 1 tot en met 90 (`scripts/concept-meting.mjs:5`).
    - Telt de pogingen in `mail_concept_poging` in die periode per uitkomst en reden; een lege reden heet `(onbekend)` (`scripts/concept-meting.mjs:8-11`). Die pogingen komen uit `schrijf` (deze ronde, op verzoek en als opdracht) en uit de ronde zelf bij `geen_concept` (`mail/concepten-ai.mjs:244`, `mail/concepten-ai.mjs:327`, `mail/concepten-ai.mjs:388`).
    - De wachttijd in minuten van binnenkomst van het bronbericht tot het maken van het concept, voor concepten met `bron = 'ai'` in die periode zonder rij in `mail_concept_opdracht` (`scripts/concept-meting.mjs:12-15`). Het script geeft het aantal, de mediaan en p90: de waarde op plek `floor(q * n)` van de gesorteerde lijst, of `-` zonder concepten (`scripts/concept-meting.mjs:16-17`).
    - Alleen tellingen, nooit een onderwerp of tekst (`scripts/concept-meting.mjs:2`).
- **Gegevens:** leest `mail_threads`, `mailboxes`, `gmail_connections`, `mailbox_grants`, `mail_regel_stand`, `mail_messages`, `mail_bak`, `mail_weging`, `mail_drafts`, `mail_concept_opdracht`, `mail_werkitem`; schrijft `mail_concept_poging`, `mail_weging_dag`, `mail_drafts` (via `maakAi`). De meting leest `mail_concept_poging`, `mail_drafts`, `mail_messages` en `mail_concept_opdracht` (`scripts/concept-meting.mjs:8-15`).
- **Toets:** `mail/toets.mjs:1555` (AI-concepten); `voorstel-toets.mjs:84` (een voorstel, Gmail niet aangeroepen). Voor het script `scripts/concept-meting.mjs` geen toets gevonden (zoekopdracht op `concept-meting`).
- **Zekerheid:** `[gecontroleerd]`. Welke concepten met `bron = 'ai'` zonder opdracht in de wachttijd vallen naast die van deze ronde, staat in [knelpunten](../../knelpunten.md) (punt 19).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `conceptRonde`, `schrijf`, `maakAi` | `mail/concepten-ai.mjs:193`, `mail/concepten-ai.mjs:275`, `mail/concepten.mjs:258` |
| `concept-meting` (script) | `scripts/concept-meting.mjs:5`, `scripts/concept-meting.mjs:8`, `scripts/concept-meting.mjs:13` |
