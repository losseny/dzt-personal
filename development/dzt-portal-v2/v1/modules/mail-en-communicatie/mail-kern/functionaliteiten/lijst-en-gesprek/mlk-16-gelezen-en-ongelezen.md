# MLK-16 Gelezen en ongelezen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** gelezen is persoonlijk. Als het gesprek echt zichtbaar is, bevestigt het scherm de berichten uit het leesbewijs; Markeer ongelezen haalt die bevestiging weer weg.
- **Stand in v1:** aan (`mail/routes.mjs:756-760`). `[gecontroleerd]`.
- **Wie:** wie een grant heeft en het leesbewijs kreeg.
- **Schermen:** Command `#gesprek/<id>`: gelezen pas als het venster zichtbaar is en het gesprek open staat (`app.js:4236-4243`); Markeer ongelezen (`app.js:4231-4234`). Het losse venster bevestigt bij het openen (`mailclient/scherm.js:93-96`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/read` (`mail/routes.mjs:756-759`); `POST /api/v1/threads/:id/unread` (`mail/routes.mjs:760`); `leesstatus` (`mail/routes.mjs:376-393`).
- **Regels:** alleen de berichten uit een geldig leesbewijs van deze actor en dit gesprek, nooit "de huidige laatste versie" (`mail/routes.mjs:375`, `mail/routes.mjs:379-383`). Een verlopen of onbekend leesbewijs, of een andere generatie van de verbinding, geeft 409 `read_receipt_expired` (`mail/routes.mjs:382-384`). Het antwoord zegt of het gesprek nog ongelezen is (`mail/routes.mjs:388-391`). Bij gelezen volgt ook MLK-17 (`mail/routes.mjs:758`).
- **Gegevens:** schrijft en wist `mail_read_receipts`; leest `mail_read_tokens`.
- **Toets:** `mail/toets.mjs:278-285`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesstatus`, `'POST /threads/:id/read'`, `'POST /threads/:id/unread'` | `mail/routes.mjs:376`, `mail/routes.mjs:756`, `mail/routes.mjs:760` |
