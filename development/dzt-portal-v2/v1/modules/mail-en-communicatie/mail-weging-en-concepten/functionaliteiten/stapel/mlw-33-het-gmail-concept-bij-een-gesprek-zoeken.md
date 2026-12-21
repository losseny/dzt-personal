# MLW-33 Het concept bij een gesprek vinden (Open concept)

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke knop "Open concept" komt bij dezelfde kaart in de stapel: bij een open voorstel op dat gesprek de kaart van het voorstel, anders het Gmail-concept bij het gesprek of bij het DZT-concept.
- **Stand in v1:** aan (`mail/routes.mjs:804-819`). `[gecontroleerd]`.
- **Wie:** een grant op de mailbox van het gesprek, of de eigenaar van het concept (`mail/routes.mjs:807-810`).
- **Schermen:** Command `#concept/<id>` stuurt hiermee door naar `#concepten?id=` of `#gesprek/<id>` (`app.js:4446-4451`).
- **Routes, functie of taak:** `GET /api/v1/concepten/zoek?id=` (`mail/routes.mjs:804-819`); de logica staat in de facade; `openVoorstel` (`mail/stapel.mjs:260`).
- **Regels:** het id moet een uuid zijn, anders 400 (`mail/routes.mjs:806`); een open voorstel gaat voor, zonder Gmail te vragen (`mail/routes.mjs:813-815`); daarna de Gmail-lijst: het concept zelf of het eerste concept in hetzelfde Gmail-gesprek (`mail/routes.mjs:816-818`). Alleen lezen.
- **Gegevens:** leest `mail_threads`, `mailbox_grants`, `mail_drafts`.
- **Toets:** `mail/toets.mjs:3140` (blok Concepten-stapel); een aparte bewering over `zoek` is niet gevonden in de gelezen regels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De route `zoek`, `openVoorstel`, `toonConcept` | `mail/routes.mjs:804`, `mail/stapel.mjs:260`, `app.js:4446` |
