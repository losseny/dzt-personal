# RGL-28 Een beantwoorde mailstap gaat op Te bevestigen

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke vijf minuten zoekt een ronde de mailstappen (Kind `draft`) die de volgende stap van een open zakelijke keten zijn. Is in het Gmail-gesprek van die stap de afzender beantwoord, dan gaat de stap op Te bevestigen. De eigenaar bevestigt met Afvinken. Nooit Klaar.
- **Stand in v1:** achter de flag `ketens.beantwoord` (beginwaarde false, `migraties/303-mail-sync.sql:4-6`); uit geeft de taak `uit` (`server.mjs:1821`). `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen scherm; de stap verschijnt daarna als Te bevestigen op Ketens en Vandaag.
- **Routes, functie of taak:** taak `keten-beantwoord`, `elke('keten-beantwoord', 5 * 60e3, …)` (`server.mjs:1820-1825`), soort `regel` (`achtergrond.mjs:41`); `beantwoordRonde` (`ketens/mailsync.mjs:115-140`), `beantwoordKandidaten` (`ketens/mailsync.mjs:79-87`), `beantwoordeGesprekken` (`ketens/mailsync.mjs:96-109`).
- **Regels:**
  - Zonder lees- of schrijfsleutel: `geen_sleutel`; niet gelezen: `niet_gelezen`; niets te doen: `niets` (`ketens/mailsync.mjs:116-123`).
  - Kandidaat: keten zakelijk, niet Klaar of Gepauzeerd; volgende stap met Kind `draft`, status Open of Huidige stap en een Gmail-gesprek (`ketens/mailsync.mjs:82-84`).
  - Beantwoord: na het nieuwste inkomende bericht van de afzender van buiten (een bounce en het eigen domein tellen achteraan) ging een eigen bericht naar hem of naar zijn Reply-To van buiten; daarna kwam geen bounce (`ketens/mailsync.mjs:89-109`).
  - Hooguit `MAX_STAPPEN` (5) per ronde (`ketens/mailsync.mjs:21`, `ketens/mailsync.mjs:122`).
  - Per stap vers lezen en opnieuw keuren; anders overgeslagen (`ketens/mailsync.mjs:128-129`). Een netwerkfout of afwijkende teruglezing telt als onbekend; de rest gaat door (`ketens/mailsync.mjs:130-135`).
  - Audit `keten.beantwoord` of `keten.beantwoord_onbekend` op `keten_stap` met keten en HTTP-status, zonder gebruiker (`ketens/mailsync.mjs:136`).
  - In het log alleen tellingen (`server.mjs:1823`).
- **Gegevens:** leest `mail_threads`, `mail_messages`; schrijft Status en Laatste beweging van de stap; `audit_event`.
- **Toets:** `ketens/toets.mjs:313`, `ketens/toets.mjs:322`; `kantoor/toets.mjs:1668`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `beantwoordRonde`, `beantwoordKandidaten`, `beantwoordeGesprekken` | `ketens/mailsync.mjs:115`, `ketens/mailsync.mjs:79`, `ketens/mailsync.mjs:96` |
| De taak `keten-beantwoord` | `server.mjs:1820` |
