# MLK-31 Het vak Mail op project en klantkaart

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gesprekken die aan een project hangen, of aan een project van een klant, als lijst voor het vak Mail op de projectpagina en de klantkaart. Alleen lezen.
- **Stand in v1:** aan voor de route (`mail/routes.mjs:475-488`). Welke schermen het vak tonen, hoort bij de modules van project en klant. `[gecontroleerd]`.
- **Wie:** alleen de eigenaar met `cc.eigenaar`; anders 404 (`mail/routes.mjs:477`).
- **Schermen:** de projectpagina en de klantkaart (andere modules); een klik opent `/mail#<id>` (`mailclient/scherm.js:302-303`).
- **Routes, functie of taak:** `GET /api/v1/projectmail/:projectId` en `GET /api/v1/klantmail/:klantId` (`mail/routes.mjs:475-488`).
- **Regels:** het id is een getal van hooguit 9 cijfers (`mail/routes.mjs:475`). Alleen gesprekken uit mailboxen met een grant (`mail/routes.mjs:480`). Bij een klant ook projecten waar de klant `via_klant_id` is (`mail/routes.mjs:483`). Privé gewogen gesprekken vallen weg (`mail/routes.mjs:484`). Hooguit 100, nieuwste eerst (`mail/routes.mjs:485`).
- **Gegevens:** leest `mail_thread_projects`, `project`, `mail_threads`, `mailbox_grants`, `mail_messages`, `mail_weging`.
- **Toets:** `mail/toets.mjs:3900-3903`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De route `projectmail` en `klantmail`, `isEigenaar` | `mail/routes.mjs:475`, `mail/routes.mjs:399` |
