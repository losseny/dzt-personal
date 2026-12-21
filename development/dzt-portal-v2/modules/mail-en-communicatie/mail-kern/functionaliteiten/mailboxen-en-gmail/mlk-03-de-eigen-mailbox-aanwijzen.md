# MLK-03 De eigen mailbox aanwijzen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker wijst zijn eigen mailadres aan als mailbox van DZT Mail en krijgt daarop de rol `editor`.
- **Stand in v1:** aan (`mail/routes.mjs:566-595`). `[gecontroleerd]`.
- **Wie:** `mail.beheer` (`mail/routes.mjs:567`); rollen admin (`migraties/105-mail-v1.sql:55`) en techlead (`migraties/1560-techlead-rechten.sql:15`).
- **Schermen:** Command `#mail/instellingen`, knop Mijn mailbox aanwijzen, alleen als er nog geen mailbox is (`app.js:4400-4406`).
- **Routes, functie of taak:** `POST /api/v1/mailboxes` zonder `soort: 'support'` (`mail/routes.mjs:583-594`).
- **Regels:** het adres moet gelijk zijn aan het e-mailadres van de ingelogde gebruiker; anders 403 (`mail/routes.mjs:583-585`). Een bestaand adres wordt niet dubbel gemaakt (`ON CONFLICT (address)`, `mail/routes.mjs:587-588`). Heeft een ander de mailbox al als editor, dan 409 "mailbox hoort bij een ander" (`mail/routes.mjs:590-591`). Alles in één transactie met audit `mailbox.registered` (`mail/routes.mjs:592`).
- **Gegevens:** schrijft `mailboxes`, `mailbox_grants`, `audit_events`.
- **Toets:** `mail/toets.mjs:142` en `mail/toets.mjs:155` (fase 1 en 2).
- **Zekerheid:** `[gecontroleerd]`. Hoe een tweede gebruiker als `reader` op een mailbox komt, staat niet in de gelezen code `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /mailboxes'` (gewoon) | `mail/routes.mjs:583` |
