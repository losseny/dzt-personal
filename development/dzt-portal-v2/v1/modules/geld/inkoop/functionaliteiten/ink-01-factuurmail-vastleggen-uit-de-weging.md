# INK-01 Een factuurmail vastleggen uit de weging

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** als de mailweging een gesprek als `factuur` heeft gewogen, legt de module het nieuwste inkomende bericht vast als
  inkoopfactuur. Sinds de labelronde (INK-02) gebeurt dat alleen nog in de schaduw: de rij is nergens te zien.
- **Stand in v1:** de haak draait alleen met de sleutel `inkoopfactuur` op `schaduw` of `aan` (`mail/acties.mjs:332`). Ook op `aan`
  legt hij alleen in de schaduw vast (`inkoop/inkoop.mjs:94-96`). Beginwaarde van de sleutel: `schaduw`
  (`migraties/1059-inkoopfactuur.sql:35`).
- **Wie:** geen gebruiker; de mailactieronde.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `inkoopUitWeging` (`inkoop/inkoop.mjs:91-97`), aangeroepen in de mailactieronde (`mail/acties.mjs:330-335`);
  `inkoopReden` (`inkoop/inkoop.mjs:52-62`); `legVast` (`inkoop/inkoop.mjs:69-88`).
- **Regels:**
  - De keuring `inkoopReden` geeft een vaste reden of `null` (ja): geen soort `factuur` (`geen-factuur`); geen regel en geen bewijs
    (`geen-bewijs`); zonder regel moet de woordtoets `WOORDTOETS.factuur` op bewijs en onderwerp slagen (`woordtoets`); privé of
    `lijktPrive` (`prive`); spam (`reclame-model`); geen afzender of een afzender van het eigen domein (`eigen`)
    (`inkoop/inkoop.mjs:53-61`).
  - `legVast` neemt alleen een inkomend bericht dat niet bij de provider is verwijderd (`inkoop/inkoop.mjs:71-73`).
  - De leverancier is de naam uit het From-veld, anders het domein, anders het adres, anders `(onbekend)`, hooguit 200 tekens; het
    onderwerp hooguit 300 tekens (`inkoop/inkoop.mjs:74-76`).
  - Klant en project alleen als precies één actief project een code van minstens drie tekens heeft die in het onderwerp staat
    (`inkoop/inkoop.mjs:77-79`).
  - Eén rij per bericht (`ON CONFLICT (bericht_id)`); een bestaande schaduwrij wordt alleen zichtbaar als de nieuwe aanroep niet in de
    schaduw is (`inkoop/inkoop.mjs:83`). Uitkomst `nieuw`, `zichtbaar`, `al` of `niets` (`inkoop/inkoop.mjs:87`).
  - `bron` is `regel` als een mailregel de soort gaf, anders `model` (`inkoop/inkoop.mjs:86`).
  - Een fout in de haak wordt geteld als `inkoop_fout`; de mailronde gaat door (`mail/acties.mjs:333-334`).
- **Gegevens:** leest `mail_messages`, `mail_threads`, `project`; schrijft `inkoopfactuur`.
- **Toets:** `inkoop/toets.mjs:8-21` (keuring), `inkoop/toets.mjs:140-199` (haak, schaduw, geen tweede rij).
- **Zekerheid:** `[gecontroleerd]`. Hoe de weging de soort `factuur` bepaalt, hoort bij de module `mail-weging-en-concepten` en is
  hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `inkoopReden` | `inkoop/inkoop.mjs:52` |
| `legVast` | `inkoop/inkoop.mjs:69` |
| `inkoopUitWeging` | `inkoop/inkoop.mjs:91` |
| De haak in de mailactieronde | `mail/acties.mjs:330` |
