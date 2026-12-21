# MLW-14 Het beleid van de mailacties zetten

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet per sleutel de stand uit, schaduw of aan met een script op de server en ziet de tellingen van de laatste zeven dagen.
- **Stand in v1:** aan; alleen via het script. De app kan het beleid niet wijzigen: de rol van de app heeft geen INSERT, UPDATE of DELETE op `mail_actie_beleid` (`migraties/118-mail-acties.sql:34-36`). `[gecontroleerd]`.
- **Wie:** wie het script draait met de databaserol `eigenaar` (`scripts/mail.mjs:101`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `npm run mail -- acties` (`scripts/mail.mjs:8`, `scripts/mail.mjs:96-135`).
- **Regels:** de sleutel moet in `SLEUTELS` staan of `alles` zijn (`scripts/mail.mjs:126`, `mail/acties.mjs:86`). `aan` alleen per sleutel en alleen voor een vaste lijst sleutels met een uitvoerder (`scripts/mail.mjs:107-108`). Bij sommige sleutels een melding over de toestemming of de gevolgen (`scripts/mail.mjs:110-124`). Daarna het beleid, de tellingen per stand en doen en of de Notion-sleutel er is (`scripts/mail.mjs:129-134`). De database dwingt de sleutels af met een CHECK die per migratie opnieuw wordt opgebouwd (`migraties/599-mail-potlood-beleid.sql:5-9`).
- **Gegevens:** schrijft `mail_actie_beleid`; leest `mail_actie`, `mail_weging`, `mail_koppelregel`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels `scripts/mail.mjs:96-135`; regel 108 is afgekapt gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht `acties` | `scripts/mail.mjs:96` |
