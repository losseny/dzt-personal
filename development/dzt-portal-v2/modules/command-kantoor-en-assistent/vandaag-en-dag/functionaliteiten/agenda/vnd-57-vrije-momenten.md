# VND-57 Vrije momenten

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vrije momenten voor één of meer mensen tegelijk uit hun agenda's, voor "Plan dit" en een afspraakvoorstel in de mail. Alleen lezen.
- **Stand in v1:** aan (`agenda.mjs:267-343`).
- **Wie:** wie de aanroepende module laat (`mail/concepten-ai.mjs:50`).
- **Schermen:** geen in deze module.
- **Routes, functie of taak:** `vrijeMomenten` (`agenda.mjs:325`), `vrijeMomentenUit` (`agenda.mjs:303`), `bezet` (`agenda.mjs:289`); hulpen `klok`, `dagVan`, `amsTijd`, `isoAms`, `plusDagen` (`agenda.mjs:270-286`).
- **Regels:**
  - Alleen werkdagen, vanaf morgen, binnen de werkdag (standaard 09:00-17:00), hooguit één per dag, het eerste gat van de gevraagde duur (`agenda.mjs:298-318`).
  - Afgezegd of "beschikbaar" telt niet als bezet; een reistijd kan om elk blok heen (`agenda.mjs:288-296`).
  - Wie niet te lezen is, staat in `onbekend` en telt nooit als vrij; niemand gelezen = geen moment (`agenda.mjs:320-339`).
  - Feestdagen uit `mail/planblok.mjs` vallen weg (`agenda.mjs:340-342`).
  - Amsterdamse tijd, ook rond de omschakeling (`agenda.mjs:272-280`).
- **Gegevens:** geen.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bezet`, `vrijeMomentenUit`, `vrijeMomenten` | `agenda.mjs:288-343` |
