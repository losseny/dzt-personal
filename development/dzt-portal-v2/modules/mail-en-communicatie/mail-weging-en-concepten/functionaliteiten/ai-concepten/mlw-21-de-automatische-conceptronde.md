# MLW-21 De automatische conceptronde: een antwoordvoorstel

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na de weging schrijft het model hooguit één antwoordconcept per ronde voor een vraag van een bekende relatie. Het concept is een voorstel: het staat alleen in DZT (de stapel) en gaat pas op de klik van de gebruiker naar Gmail.
- **Stand in v1:** achter de flag `mail.concepten` (beginwaarde false, `migraties/114-mail-ai-concepten.sql:15-16`; `mail/concepten-ai.mjs:194`). Deze ronde roept Gmail nooit aan, ook niet met de flag aan (`mail/concepten-ai.mjs:188-192`, `mail/concepten-ai.mjs:253-254`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; het concept komt op naam van wie de Gmail-koppeling van de mailbox maakte en daar `editor` is (`mail/concepten-ai.mjs:201-205`).
- **Schermen:** het voorstel staat in de stapel (MLW-29, MLW-44, MLW-45).
- **Routes, functie of taak:** `conceptRonde` (`mail/concepten-ai.mjs:193-258`) in de taak `mail-weging` (`server.mjs:1911-1912`); `schrijf` (`mail/concepten-ai.mjs:275-333`).
- **Regels:**
  - Hooguit `DAG_MAX` (50) per dag (`mail/concepten-ai.mjs:22`, `mail/concepten-ai.mjs:196`).
  - Kandidaat: inkomend in de Inbox van de laatste `DAGEN` (7) dagen of vergeten mail (`mail/concepten-ai.mjs:22`, `mail/concepten-ai.mjs:207-211`); poort bekende relatie of eigen eerder bericht (`mail/concepten-ai.mjs:212`); bak todo en niet op Klaar (`mail/concepten-ai.mjs:213`); geen open concept, geen eerdere poging voor deze versie, geen opdracht bezig (`mail/concepten-ai.mjs:214-216`); niet privé (`mail/concepten-ai.mjs:220`); niet al aan de afzender geantwoord (`mail/concepten-ai.mjs:222-224`); een open antwoord- of afspraakitem of een gekeurde vraag (`mail/concepten-ai.mjs:227-229`).
  - Voorrang: sales of een offerte in het onderwerp, dan een gesprek met een antwoorditem, dan het nieuwste (`mail/concepten-ai.mjs:232-234`).
  - In de code daarna: niet voor hem, privé volgens de vaste toets of een uitnodiging zonder dag: één poging `geen_concept` met een reden, zonder model; tot tien zulke gesprekken per ronde (`mail/concepten-ai.mjs:197-199`, `mail/concepten-ai.mjs:236-247`).
  - Eén tegelijk per gesprek met de opdrachten op verzoek (`mail/concepten-ai.mjs:248-252`, `mail/concepten-ai.mjs:346`).
  - Het model is Sonnet met een tijdslimiet van 5 minuten (`mail/concepten-ai.mjs:193`). De keuring staat in MLW-26.
  - Het concept krijgt `voorstel = 'antwoord'` (`mail/concepten-ai.mjs:254`).
- **Gegevens:** leest `mail_threads`, `mailboxes`, `gmail_connections`, `mailbox_grants`, `mail_regel_stand`, `mail_messages`, `mail_bak`, `mail_weging`, `mail_drafts`, `mail_concept_opdracht`, `mail_werkitem`; schrijft `mail_concept_poging`, `mail_weging_dag`, `mail_drafts` (via `maakAi`).
- **Toets:** `mail/toets.mjs:1555` (AI-concepten); `voorstel-toets.mjs:84` (een voorstel, Gmail niet aangeroepen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `conceptRonde`, `schrijf`, `maakAi` | `mail/concepten-ai.mjs:193`, `mail/concepten-ai.mjs:275`, `mail/concepten.mjs:258` |
