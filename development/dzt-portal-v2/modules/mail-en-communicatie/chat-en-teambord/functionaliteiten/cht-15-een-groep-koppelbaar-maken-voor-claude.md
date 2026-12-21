# CHT-15 Een groep koppelbaar maken voor Claude

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lid van een groep zet "Laat Claude meelezen" aan of haalt het weg; de rest van de groep krijgt daarover een melding.
- **Stand in v1:** achter de flag `chat.koppeling` (beginwaarde false, `migraties/1436-chat-koppelbaar.sql:11-13`). Uit: geen regel in het scherm en de route geeft 404 (`chat/routes.mjs:69`, `chat/routes.mjs:216`).
- **Wie:** elk lid van een groep met een naam en minstens `MIN_LEDEN` (3) leden (`chat/routes.mjs:16`, `chat/routes.mjs:219`).
- **Schermen:** de regel onder de titel van het gesprek met de knop "Laat Claude meelezen" of "Haal Claude weg" en een bevestiging bij aanzetten (`zetKoppel`, `werk/scherm.js:4659-4672`). De tekst van de bevestiging en de regel noemen een naam die hard in de code staat (`werk/scherm.js:4665`, `werk/scherm.js:4670`; namen niet overgenomen).
- **Routes, functie of taak:** `POST /api/chat/:id/koppelbaar` met `{ aan }` (`chat/routes.mjs:214-229`); de stand als `koppel` in `GET /api/chat/:id` zonder `na` (`koppelStand`, `chat/routes.mjs:68-74`, `chat/routes.mjs:211`).
- **Regels:**
  - `aan` moet waar of onwaar zijn (`chat/routes.mjs:217`).
  - Het gesprek wordt met `FOR UPDATE` gelezen; is het geen groep met naam en drie leden, dan 400 (`chat/routes.mjs:218-219`).
  - Is de stand al zoals gevraagd, dan verandert er niets en komt er geen melding (`chat/routes.mjs:220`).
  - Aan zet `koppelbaar_door` en `koppelbaar_sinds`; uit maakt ze leeg (`chat/routes.mjs:221-222`). De database eist dat ze samen leeg of gevuld zijn en dat het gesprek een naam heeft (`migraties/1436-chat-koppelbaar.sql:9`).
  - Elk ander lid krijgt via `inbox_meld` een regel van soort `chat` met "<naam> laat Claude meelezen in "<groep>"" of "haalt Claude weg uit", zonder berichttekst; de sleutel bevat aan of uit en het moment, dus elke wissel geeft een nieuwe regel (`chat/routes.mjs:223-226`).
  - Audit `chat.koppelbaar` met alleen `aan` (`chat/routes.mjs:227`).
  - Er is geen grens op wie weghaalt: elk lid kan het, ook als een ander het aanzette (`chat/routes.mjs:214-222`).
- **Gegevens:** schrijft `chat_gesprek` (`koppelbaar_door`, `koppelbaar_sinds`), `inbox`, `audit_event`; leest `chat_lid`.
- **Toets:** `chat/toets.mjs:148-267` (blok koppelbare groepen, met de schakelaar uit op `chat/toets.mjs:171`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KOPPEL_VLAG`, `MIN_LEDEN`, `koppelStand` | `chat/routes.mjs:15-16`, `chat/routes.mjs:68` |
| `'POST /api/chat/:id/koppelbaar'` | `chat/routes.mjs:214` |
| `zetKoppel` | `werk/scherm.js:4662` |
| Terugdraaien | `migraties/terug/1436-chat-koppelbaar.sql` |
