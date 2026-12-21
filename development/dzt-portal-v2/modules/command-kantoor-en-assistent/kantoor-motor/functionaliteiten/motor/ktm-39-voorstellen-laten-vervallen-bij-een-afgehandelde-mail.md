# KTM-39 Voorstellen laten vervallen bij een afgehandelde mail

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** is een mailgesprek klaar, gearchiveerd, verwijderd of beantwoord, dan vervallen de open voorstellen erop (antwoordconcept, Klaar), uit welk gesprek ook. Een besluit dat al genomen is blijft staan.
- **Stand in v1:** aan; vanuit de meldronde alleen met `kantoor.afgehandeld` aan (`kantoor/motor.mjs:1077`), vanuit DZT Mail na Klaar altijd (`mail/routes.mjs:151`). `[gecontroleerd]`
- **Wie:** het systeem.
- **Schermen:** geen; het voorstel toont geen knoppen meer.
- **Routes, functie of taak:** `vervalZaak` (`kantoor/motor.mjs:1035-1042`); in de meldronde (`kantoor/motor.mjs:1094-1096`, `kantoor/motor.mjs:1104-1107`); aangeroepen door DZT Mail als `vervalKantoor` (`mail/routes.mjs:151`).
- **Regels:** bij klaar, gearchiveerd of verwijderd vervallen `concept` en `klaar`; bij beantwoord alleen `concept` (`kantoor/motor.mjs:1036`). Markering `gedaan` en `vervallen`, niet `ja` (`kantoor/motor.mjs:1040`, `kantoor/motor.mjs:1093`). Een voorstel waarop de eigenaar nu Ja zegt, wordt overgeslagen (`SKIP LOCKED`, `kantoor/motor.mjs:1038-1041`). Voorstellen over een gesprek dat nooit als vraag gemeld is, van de laatste zeven dagen, vallen onder dezelfde regel (`kantoor/motor.mjs:1104-1107`).
- **Gegevens:** schrijft `kantoor_bericht`.
- **Toets:** `kantoor/toets.mjs:1518`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vervalZaak`, `vervalKantoor` | `kantoor/motor.mjs:1035`, `mail/routes.mjs:151` |
