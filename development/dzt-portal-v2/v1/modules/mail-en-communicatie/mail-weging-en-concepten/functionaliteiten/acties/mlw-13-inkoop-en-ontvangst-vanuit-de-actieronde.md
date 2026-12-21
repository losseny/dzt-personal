# MLW-13 Inkoopfactuur, inkoopstatus, verzendmail en offertewijziging vanuit de actieronde

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de actieronde geeft gewogen mail door aan andere modules: een factuur naar het overzicht van inkoopfacturen, een orderbevestiging met `[OF-` naar de inkoopstatus, een verzendmail naar Onderweg en een gevraagde offerteaanpassing naar de offertewijziging. Voor inkoop, inkoopstatus en verzendmail roept deze module alleen aan; het werk staat in die modules. De offertewijziging (`mail/offertewijziging.mjs`) hoort sinds 21 december 2026 bij deze module zelf; zij staat beschreven in [MLW-47](../offertewijziging/mlw-47-een-offertewijziging-herkennen.md) tot en met [MLW-49](../offertewijziging/mlw-49-de-offertewijziging-uitvoeren-en-melden.md).
- **Stand in v1:** elk achter een eigen beleidssleutel, alleen bij `schaduw` of `aan`: `inkoopfactuur` (`mail/acties.mjs:332`), `orders.inkoopstatus` (`mail/acties.mjs:338`), `ontvangst.verzendmail` (`mail/acties.mjs:345`); de offertewijziging via `keurWijziging` (`mail/acties.mjs:304-305`). `[gecontroleerd]` voor de aanroep.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm in deze module.
- **Routes, functie of taak:** `eenGesprek` in `actieRonde` (`mail/acties.mjs:303-350`): `inkoopUitWeging` (`inkoop/inkoop.mjs`), `bijBevestiging` (`orders/inkoopstatus.mjs`), `bijVerzendmail` (`ontvangst/ontvangst.mjs`), `herkenWijziging` en `keurWijziging` (`mail/offertewijziging.mjs`).
- **Regels:** inkoopfactuur alleen bij soort factuur (`mail/acties.mjs:332`); inkoopstatus alleen als de order als dossier werd herkend (`mail/acties.mjs:338`); verzendmail krijgt mee of het privé of spam is (`mail/acties.mjs:347`); de wijziging alleen per binnenkomend klantbericht in een salesgesprek (`mail/acties.mjs:303-305`). Een fout in een van deze aanroepen geeft alleen een code in het log (`mail/acties.mjs:333`, `mail/acties.mjs:340`, `mail/acties.mjs:348`).
- **Gegevens:** via de andere modules; voor de offertewijziging zie MLW-47.
- **Toets:** `inkoop/toets.mjs`, `orders/toets.mjs` (niet gelezen); de offertewijziging: `kantoor/toets-prijsaanvraag.mjs:91-110` (zie MLW-47).
- **Zekerheid:** `[gecontroleerd]` voor de aanroep; wat de andere modules doen is hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De doorgifte in `eenGesprek` | `mail/acties.mjs:303`, `mail/acties.mjs:330`, `mail/acties.mjs:336`, `mail/acties.mjs:343` |
