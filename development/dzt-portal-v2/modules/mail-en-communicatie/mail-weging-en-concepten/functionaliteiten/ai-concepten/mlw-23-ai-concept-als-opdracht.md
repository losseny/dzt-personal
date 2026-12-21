# MLW-23 AI-concept als opdracht (de veeg en het bakje)

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een veeg naar concept of een klik in de werklijst maakt een opdracht met een bewaarde stand: bezig, klaar, geen of mislukt. De stand is zichtbaar op elk toestel en overleeft een herstart. Na een veeg gaat het concept als concept in Gmail.
- **Stand in v1:** aan (`mail/routes.mjs:719-727`; tabel `migraties/121-mail-concept-opdracht.sql:4-16`). `[gecontroleerd]`.
- **Wie:** een `editor`-grant op de mailbox (`mail/concept-opdracht.mjs:30-32`).
- **Schermen:** Command, de werklijst (`app.js:5560`, `app.js:5599`) en Maak concept (`app.js:8413`, `app.js:8417`, `app.js:8013-8014`); de stand `aiDraft` in de lijst en het gesprek (`mail/routes.mjs:195`, `mail/routes.mjs:226`, `mail/routes.mjs:256`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/ai-draft` met `achtergrond: true` (`mail/routes.mjs:719-727`); `vraagConcept` (`mail/concept-opdracht.mjs:29-45`), `voerConceptUit` (`mail/concept-opdracht.mjs:48-81`), `opdrachtVorm` (`mail/concept-opdracht.mjs:97-98`); de taak `mail-concept-opdracht` elke 2 minuten, soort `ai` (`server.mjs:1857-1863`, `achtergrond.mjs:39`) met `conceptOpdrachtRonde` (`mail/concept-opdracht.mjs:84-94`).
- **Regels:**
  - Eén opdracht per gesprek, versie en soort (`migraties/124-mail-afspraak-herinnering.sql:13-14`). Opnieuw mag na `mislukt`, als het concept weg of verstuurd is, na `geen` alleen bij een klik, of als een eerder voorstel weg of in Gmail is (`mail/concept-opdracht.mjs:33-43`).
  - Uitvoeren: eerst `maakAiConcept` of `schrijfHerinnering`; `ai_uit` wordt als code bewaard (`mail/concept-opdracht.mjs:53-55`). Een open eigen AI-concept telt als klaar; een eigen concept van de mens of een open voorstel geeft `geen` met `al_concept` of `al_voorstel` (`mail/concept-opdracht.mjs:58-67`).
  - Gmail: alleen met een koppeling (de veeg), nooit een open voorstel; een tweelingadres geeft `adres_tweeling` (`mail/concept-opdracht.mjs:72-77`).
  - De taak: een opdracht die langer dan `MAX_BEZIG_UUR` (2) uur op bezig staat wordt `mislukt` met code `verlopen` (`mail/concept-opdracht.mjs:22-23`, `mail/concept-opdracht.mjs:87-89`); daarna hooguit één opdracht per keer, oudste eerst (`mail/concept-opdracht.mjs:90-93`). De taak geeft de Gmail-koppeling mee (`server.mjs:1860`).
  - Wat al loopt staat in het geheugen van het proces (`mail/concept-opdracht.mjs:18`, `mail/concept-opdracht.mjs:49-50`). In het log alleen codes (`mail/concept-opdracht.mjs:19-21`).
- **Gegevens:** schrijft `mail_concept_opdracht`; leest `mail_threads`, `mailbox_grants`, `mail_drafts`, `app_users`.
- **Toets:** `mail/toets.mjs:1160`, `mail/toets.mjs:1635`; `voorstel-toets.mjs:115` (een open voorstel gaat niet via een opdracht naar Gmail).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vraagConcept`, `voerConceptUit`, `conceptOpdrachtRonde`, `opdrachtVorm` | `mail/concept-opdracht.mjs:29`, `mail/concept-opdracht.mjs:48`, `mail/concept-opdracht.mjs:84`, `mail/concept-opdracht.mjs:97` |
| De taak `mail-concept-opdracht` | `server.mjs:1859` |
