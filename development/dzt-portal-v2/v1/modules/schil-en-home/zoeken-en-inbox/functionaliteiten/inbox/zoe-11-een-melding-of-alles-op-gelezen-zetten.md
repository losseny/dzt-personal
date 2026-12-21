# ZOE-11 Een melding of alles op gelezen zetten

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker zet één melding op gelezen of alles in één keer. Met het chat-icoon in beeld zet "Alles gelezen" in het belletje alleen de notificaties op gelezen en laat het chat en vermeldingen staan.
- **Stand in v1:** aan.
- **Wie:** elk aangemeld account behalve de agent; alleen de eigen regels (`inbox/routes.mjs:37`, `inbox/routes.mjs:65`).
- **Schermen:** het venster van het belletje: een tik op een regel zet hem op gelezen en opent hem (`inbox/inbox.js:329`); de knop Gelezen in de regel (`inbox/inbox.js:243`); de knop Alles gelezen in de kop (`inbox/inbox.js:261-266`). Op Home zet een klik in het Postvak de regel op gelezen via `dztInbox.kies` (`inbox/inbox.js:358`).
- **Routes, functie of taak:** `POST /api/inbox` met `{ id }` of `{ alles: true }`, optioneel met `zonderGesprek: true` (`inbox/routes.mjs:36`, `inbox/routes.mjs:63-67`). Dezelfde route dient ook [ZOE-12](zoe-12-een-melding-wegvegen-en-terugzetten.md), [ZOE-13](zoe-13-alles-weg-en-ongedaan.md) en [ZOE-14](zoe-14-oude-regels-opruimen-na-30-dagen.md).
- **Regels:**
  - `zonderGesprek` mag alleen de waarde `true` hebben, anders 400 (`inbox/routes.mjs:43-44`).
  - Zonder `alles: true` moet `id` uit 1 tot 15 cijfers bestaan en een geldig id zijn; `zonderGesprek` mag er dan niet bij. Met `alles: true` mag er geen `id` bij. Anders 400 "id of alles" (`inbox/routes.mjs:63-64`). Een geldig id is een geheel getal tot en met 2147483647 (`hulp.mjs:9`).
  - De update raakt alleen regels van de gebruiker die nog ongelezen zijn; met `zonderGesprek` niet de soorten `chat` en `genoemd` (`inbox/routes.mjs:65`).
  - De update kijkt niet naar `weg`: een weggeveegde ongelezen regel wordt ook op gelezen gezet (`inbox/routes.mjs:65`).
  - Bestaat het id niet of is het van een ander, dan verandert er niets en is het antwoord toch `{ ok: true }` (`inbox/routes.mjs:65-67`).
  - De taak, het ticket of de melding zelf verandert niet (`inbox/routes.mjs:35`).
  - De route heeft geen bon in `command_receipt`: `/api/inbox` staat in `ZONDER_BON` (`server.mjs:1116`).
  - Het scherm stuurt `zonderGesprek: true` mee als het chat-icoon er is en het venster op Notificaties staat (`inbox/inbox.js:250`, `inbox/inbox.js:264`).
- **Gegevens:** schrijft `inbox.gelezen`.
- **Toets:** `inbox/toets.mjs` (regels 95-100, 141-150).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/inbox` | `inbox/routes.mjs:36` |
| Keuring van `id`, `alles` en `zonderGesprek` | `inbox/routes.mjs:42-44`, `inbox/routes.mjs:63-64` |
| De update | `inbox/routes.mjs:65` |
| `gelezen` in het scherm | `inbox/inbox.js:81` |
