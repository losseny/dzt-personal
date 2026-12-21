# PUI-49 De afloopmail aan de eigenaar

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op dezelfde twee momenten als de herinnering krijgt de eigenaar één mail per licentie met SLC, klant, product en Care Plus tot.
- **Stand in v1:** achter de flag `licentie.mail` (beginwaarde true, `migraties/1495-licentie-mail.sql:13-14`; `licentie/licentie.mjs:302`, `licentie/licentie.mjs:320`). `[gecontroleerd]`.
- **Wie:** alleen het adres `EIGENAAR`, geen invoer (`server.mjs:2379`, `licentie/licentie.mjs:326`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `licentieMailRonde` (`licentie/licentie.mjs:318-332`), in de taak `licentie` na het belletje (`server.mjs:2379`); tekst `afloopTekst` (`licentie/licentie.mjs:306-311`); verzending via `relayMail` (`licentie/licentie.mjs:22`).
- **Regels:**
  - Niet van 20:00 tot 08:00 (Amsterdam); dan `niet nu` (`licentie/licentie.mjs:303`, `licentie/licentie.mjs:320`).
  - Eén mail per SLC, einddatum en drempel: eerst een rij `bezig`, dan `verstuurd`, `onbekend` of `mislukt`; nooit opnieuw (`licentie/licentie.mjs:325-328`, `migraties/1495-licentie-mail.sql:2-3`).
  - De tekst is vast en bevat een link naar het portaal (`licentie/licentie.mjs:306-311`).
  - Een fout in de ronde houdt de taak niet tegen (`server.mjs:2379`). Het log noemt alleen aantallen per stand (`server.mjs:2380`).
- **Gegevens:** schrijft `licentie_mail`; leest `licentie`, `klant`.
- **Toets:** `licentie/toets.mjs:204`.
- **Zekerheid:** `[gecontroleerd]`; `relayMail` (`werk/escalatie.mjs`) niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `licentieMailRonde`, `afloopTekst`, `MAIL` | `licentie/licentie.mjs:318`, `licentie/licentie.mjs:306`, `licentie/licentie.mjs:302` |
