# PUI-44 Licentie vanzelf binnen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** komt er een recent agreement binnen voor een SLC, dan zet het portaal precies één open digitale inkoopregel met die SLC op binnen (5).
- **Stand in v1:** achter het beleid `orders.inkoopstatus` (`uit`, `schaduw` of `aan`) uit `mail_actie_beleid`; uit = niets, schaduw = alleen vastleggen (`licentie/licentie.mjs:165-166`, `licentie/licentie.mjs:182`). De beginstand van dat beleid hoort bij Orders `[onbekend]` in deze module. `[gecontroleerd]`.
- **Wie:** geen gebruiker; Ongedaan in Orders (commentaar `licentie/licentie.mjs:11`).
- **Schermen:** geen in deze module.
- **Routes, functie of taak:** `licentieBinnen` (`licentie/licentie.mjs:164-194`), aangeroepen in de ronde (`licentie/licentie.mjs:250`).
- **Regels:**
  - Alleen een agreement met een maildatum van de laatste 45 dagen en een Care-einddatum vanaf vandaag (`licentie/licentie.mjs:30`, `licentie/licentie.mjs:241`, `licentie/licentie.mjs:250`).
  - Kandidaten: orderstatus 1 tot 4, niet klaar, project niet afgerond, met de hele SLC of het laatste deel als los woord in tekst of omschrijving, met een digitale titel (`licentie/licentie.mjs:172-175`, `licentie/licentie.mjs:59-64`).
  - Precies één kandidaat, anders `meer_regels` of `geen_regel` (`licentie/licentie.mjs:177`).
  - Eén keer per bericht en regel, ook na Ongedaan (sleutel `licentie:<bericht>:<regel>` in `order_inkoop_actie`) (`licentie/licentie.mjs:180-181`, `licentie/licentie.mjs:186`).
  - Hooguit `MAX_PER_DAG` (20) gedane of ongedane acties per dag in Amsterdam (`licentie/licentie.mjs:183-185`, `orders/inkoopstatus.mjs:22`).
  - De regel gaat naar 5 met `nog_naar_notion` en wordt teruggelezen; het project moet nog lopen (`licentie/licentie.mjs:187-189`).
  - Audit `order.inkoop_vanzelf` met trigger `licentie` (`licentie/licentie.mjs:190`).
- **Gegevens:** schrijft `projectstap`, `project.row_version`, `order_inkoop_actie`; leest `mail_actie_beleid`, `offerte`.
- **Toets:** de regel naar 5 en het logboek (`licentie/toets.mjs:131-133`); een tweede open regel van een andere SLC blijft staan (`licentie/toets.mjs:112`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `licentieBinnen`, `slcIn` | `licentie/licentie.mjs:164`, `licentie/licentie.mjs:59` |
