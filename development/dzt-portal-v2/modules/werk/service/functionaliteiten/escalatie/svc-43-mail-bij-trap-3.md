# SVC-43 Mail bij trap 3

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eerste keer dat een ticket trap 3 haalt, gaat er één mail met vaste tekst naar de verantwoordelijke van de week en de eigenaar.
- **Stand in v1:** achter de flag `support.escalatie.mail`, beginwaarde true (`migraties/1431-escalatie-mail.sql:5-7`) en de escalatie aan. `[gecontroleerd]`.
- **Wie:** geen gebruiker; de escalatieronde.
- **Schermen:** geen.
- **Routes, functie of taak:** in `escalatieRonde` (`werk/escalatie.mjs:162-172`); `relayMail` (`werk/escalatie.mjs:102-108`); `mailTekst` (`werk/escalatie.mjs:111-116`).
- **Regels:** alleen trap 3 met `n` 0, de flag aan, de stand aan en het ticket nog van niemand (`werk/escalatie.mjs:163-164`). De ontvangers komen uit de database, nooit uit invoer (`werk/escalatie.mjs:165-166`). Verzending via de Workspace-relay met het geheim `smtp-relay`; een afzender buiten het eigen domein geeft `mislukt` (`werk/escalatie.mjs:103-107`; adres niet overgenomen). Onderwerp: sleutel en aantal werkuren; tekst: sleutel, titel (hooguit 200) en de link naar het ticket (`werk/escalatie.mjs:111-116`). In het log alleen id en stand (`werk/escalatie.mjs:170`). `relayMail` wordt ook gebruikt door `licentie/licentie.mjs` en `beveiliging/melding.mjs`.
- **Gegevens:** leest `gebruiker`, `werkitem`.
- **Toets:** `werk/toets-escalatie.mjs` `[onbekend]` of de mail getoetst wordt.
- **Zekerheid:** `[gecontroleerd]`; `stuurViaRelay` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `relayMail`, `mailTekst`, `MAIL` | `werk/escalatie.mjs:102`, `werk/escalatie.mjs:111`, `werk/escalatie.mjs:27` |
