# KNS-11 AI-voorstel voor een opvolgmail

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een stille kans laat de eigenaar met één tik een model een korte opvolgmail schrijven. De tekst wordt gekeurd en komt als voorstel in de conceptstapel van Command; hij gaat niet naar Gmail en wordt niet verstuurd.
- **Stand in v1:** aan (achter `salesapp`); de knop verschijnt alleen bij 45 of meer dagen stil met een e-mailadres (`salesapp/kern.mjs:113`, `salesapp/salesapp.js:299`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`salesapp/routes.mjs:82`).
- **Schermen:** DZT Sales › Vandaag, knop AI-voorstel (`salesapp/salesapp.js:297-299`).
- **Routes, functie of taak:** `POST /api/salesappdeal` met `veld: aivoorstel` (`salesapp/routes.mjs:103-127`); `aiPrompt` en `keurAiTekst` (`salesapp/aivoorstel.mjs:9-30`).
- **Regels:** eerst de goedkope controles: de eigenaar heeft een mailbox met rol editor in DZT Mail (`salesapp/routes.mjs:104-106`); hooguit één voorstel per kans per dag, via de audit (`salesapp/routes.mjs:107-109`); het adres van de kans is één geldig adres, geen eigen domein, niet op de spamlijst (`salesapp/routes.mjs:110-113`, `opvolgen/kern.mjs:125-132`). Het model krijgt alleen de naam van de kans, het documentnummer, de dagen stil en de taal (`salesapp/aivoorstel.mjs:9-18`). De prompt noemt een persoon en het bedrijf bij naam (`salesapp/aivoorstel.mjs:12`, namen niet overgenomen). Het model is `vraagClaudeCli` met `sonnet` en een time-out van 90 seconden (`salesapp/routes.mjs:37`). De keuring weigert minder dan 120 of meer dan 1500 tekens, adressen en links, bedragen, een tekst zonder aanhef en opmaak; gedachtestreepjes worden komma's (`salesapp/aivoorstel.mjs:7`, `salesapp/aivoorstel.mjs:21-30`). Afgekeurd = 422 en niets gemaakt (`salesapp/routes.mjs:118-119`). Het voorstel wordt een concept via `maakConcepten` met `bron = 'ai'` en `voorstel = 'opvolg'` (`salesapp/routes.mjs:120-124`). Audit `deal.aivoorstel` met opdracht, dag en concept-id, zonder tekst of adres (`salesapp/routes.mjs:125`).
- **Gegevens:** schrijft `mail_drafts` (via `mail/concepten.mjs`), `audit_event`; leest `app_users`, `mailbox_grants`, `mailboxes`, `gebruiker`, `mail_afzender_regels`, `deal`.
- **Toets:** `salesapp/toets.mjs:85` (prompt en keuring).
- **Zekerheid:** `[gecontroleerd]`. Het concept wordt gemaakt via `db` (`salesapp/routes.mjs:120`, `salesapp/routes.mjs:124`), de audit via `c` (`salesapp/routes.mjs:125`); of dat één transactie is, is niet nagegaan `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `aiPrompt`, `keurAiTekst`, `MIN_TEKST`, `MAX_TEKST` | `salesapp/aivoorstel.mjs:9`, `salesapp/aivoorstel.mjs:21`, `salesapp/aivoorstel.mjs:7` |
| Het blok `aivoorstel` | `salesapp/routes.mjs:103` |
