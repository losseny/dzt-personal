# MLN-23 Werkblokken per gesprek voor de werklijst

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de werklijst krijgt per Gmail-gesprek de werkblokken van vandaag en later, zodat een kaart het blok toont en geen tweede Inplannen aanbiedt.
- **Stand in v1:** aan (`mail/planblok.mjs:564-569`). `[gecontroleerd]`.
- **Wie:** alleen gesprekken in mailboxen waar de gebruiker editor is (`mail/planblok.mjs:566`).
- **Schermen:** de werklijst (`mail/werklijst.mjs:375`).
- **Routes, functie of taak:** `werkblokkenPerGesprek` (`mail/planblok.mjs:564-569`), in `GET /api/v1/werklijst` (mail-kern).
- **Regels:** rijen met `doen = 'planblok'` op `gepland`, `gedaan` of `onbekend` met een datum vanaf vandaag in Amsterdam (`mail/planblok.mjs:567`).
- **Gegevens:** leest `mail_actie`, `mail_threads`, `mailbox_grants`.
- **Toets:** `mail/toets.mjs:2599` (import) en volgende regels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkblokkenPerGesprek` | `mail/planblok.mjs:564` |
