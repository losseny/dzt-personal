# INK-21 Terugvullen uit oude mail en het Exact-adres zetten op de pc

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee commando's op de pc van de server. (1) Terugvullen: factuurmail die al in de database staat alsnog vastleggen (INK-01),
  droog of echt. (2) Het vaste inkoopadres en het verkoopadres van Exact zetten; de verkoopschakelaar aan of uit zetten.
- **Stand in v1:** aan, als commando.
- **Wie:** wie op de pc een commando kan draaien; terugvullen opent de database met de rol `eigenaar` (`scripts/inkoop.mjs:12`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `npm run inkoop` (`package.json:176`, `scripts/inkoop.mjs:1-20`) met `terugvullen`
  (`inkoop/inkoop.mjs:221-236`); `node inkoop/exact.mjs adres|verkoop …` (`inkoop/exact.mjs:229-256`).
- **Regels:**
  - Terugvullen: elk gesprek met weging `factuur` waarvan het nieuwste inkomende bericht binnen `dagen` binnenkwam; standaard 90, toegestaan
    1 tot 365 (`inkoop/inkoop.mjs:221-228`, `scripts/inkoop.mjs:10-11`).
  - Zonder `--schrijf` droog: alleen tellen (`al` of `zou`); met `--schrijf` per gesprek `legVast` met de huidige stand van de sleutel,
    `uit` is niets (`inkoop/inkoop.mjs:230-233`, `scripts/inkoop.mjs:19`).
  - Anders dan de weging (INK-01) kan terugvullen op `aan` zichtbare rijen maken (`inkoop/inkoop.mjs:232`, `inkoop/inkoop.mjs:96`).
    `[gecontroleerd]`
  - Het commando toont daarna per status het aantal rijen in de tabel (`scripts/inkoop.mjs:17-18`).
  - Adres inkoop: alleen een adres op `inkoop.exactonline.nl` of `.be`; de eerste keer met `aan` uit (`inkoop/exact.mjs:235-242`).
  - Verkoop: een adres op `verkoop.exactonline.nl` of `.be`, of `aan`/`uit`; `aan` alleen met een adres (`inkoop/exact.mjs:243-251`).
  - Het commando toont de stand: aan of uit en of een adres gezet is, nooit het adres zelf (`inkoop/exact.mjs:252-254`).
- **Gegevens:** terugvullen leest `mail_weging`, `mail_threads`, `mailboxes`, `mail_messages` en schrijft `inkoopfactuur`; het adres
  schrijft `instelling` (`inkoop_exact`, `verkoop_exact`).
- **Toets:** terugvullen `inkoop/toets.mjs:193-219`, `inkoop/toets.mjs:246-253`; het adrescommando: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `terugvullen` | `inkoop/inkoop.mjs:221` |
| `scripts/inkoop.mjs` | `scripts/inkoop.mjs:1` |
| Het adrescommando | `inkoop/exact.mjs:231` |
