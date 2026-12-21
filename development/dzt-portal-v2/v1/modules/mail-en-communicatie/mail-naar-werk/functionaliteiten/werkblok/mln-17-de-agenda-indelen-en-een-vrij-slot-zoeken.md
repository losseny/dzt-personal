# MLN-17 De agenda indelen en een vrij slot zoeken

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de regels waarmee een werkblok een plek krijgt: wat in de agenda bezet is (met marge en reistijd), welke dagen dicht zijn en waar het eerste vrije slot zit. Gebruikt door de ronde en door Inplannen op zijn klik.
- **Stand in v1:** aan, als onderdeel van MLN-16 en MLN-20. `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `indeling` (`mail/planblok.mjs:82-117`), `planbaar` (`mail/planblok.mjs:120-123`), `zoekSlot` (`mail/planblok.mjs:129-147`), `zoekOpties` (`mail/planblok.mjs:154-162`), `slotVrij` (`mail/planblok.mjs:303-308`), `leesStand` (`mail/planblok.mjs:271-300`), `reistijden` (`mail/planblok.mjs:236-258`).
- **Regels:**
  - Werkdag 09:00 tot 17:30, maandag tot en met vrijdag, geen feestdag, vanaf morgen, zeven dagen vooruit (`mail/planblok.mjs:33`, `mail/planblok.mjs:120-123`).
  - Rond elke afspraak 15 minuten vrij, plus de reistijd als de afspraak een fysieke plek heeft (`mail/planblok.mjs:33`, `mail/planblok.mjs:105`, `mail/planblok.mjs:108-114`).
  - Afgezegd of door hem afgewezen telt niet (`mail/planblok.mjs:85`). Een afspraak op "beschikbaar" telt niet, behalve sport, vrij of weg of een afspraak op een plek (`mail/planblok.mjs:104-106`).
  - Een hele dag vrij of weg (`outOfOffice` of het patroon `VRIJ`) maakt de dag dicht; niet bij een eigen item van DZT Mail of een rooster-item van een collega (`mail/planblok.mjs:58-60`, `mail/planblok.mjs:96-103`).
  - Een klant-, trainings- of reisdag (de dagsoort uit `vandaag/moment.mjs`) is dicht met die soort als code (`mail/planblok.mjs:49-51`, `mail/planblok.mjs:278-283`).
  - Is de reistijd naar een plek niet te berekenen, dan is die dag dicht met de reden (`mail/planblok.mjs:110-112`; zie MLN-19).
  - Reistijd: van het vertrekadres van de persoon; per adres en plek in het geheugen; een mislukte route drie uur onthouden; per persoon per dag hooguit `MAX_ROUTES_PER_DAG` routes; zonder adres of sleutel geen vraag (`mail/planblok.mjs:231-258`, `vertrekadres.mjs:18`).
  - Hooguit twee eigen blokken per dag; eigen blokken uit de agenda (herkend aan de markering) en gekozen rijen (`schaduw`, `gepland`) tellen mee (`mail/planblok.mjs:33`, `mail/planblok.mjs:89-95`, `mail/planblok.mjs:290-298`).
  - `zoekSlot`: per dag het eerste gat van de gevraagde duur, op een kwartier, binnen de werkdag (`mail/planblok.mjs:129-147`).
  - `zoekOpties`: tot drie slots; na elk slot telt dat dagdeel (ochtend tot 12:00, daarna middag) als bezet (`mail/planblok.mjs:149-162`).
- **Gegevens:** leest `gebruiker_vertrekadres`, `gebruiker`, `mail_actie`, `mail_threads`, `mailbox_grants`, `app_users` en de agenda via `leesAgenda`.
- **Toets:** `mail/toets.mjs:2305-2408` (indeling, zoekSlot, feestdag, SPORT, VRIJ), `mail/toets.mjs:2328` (zoekOpties), `mail/toets.mjs:2348` (slotVrij).
- **Zekerheid:** `[gecontroleerd]`. `dagsoort`, `fysiekePlek`, `echteRoute` en `leesAgenda` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `indeling`, `zoekSlot`, `zoekOpties`, `slotVrij`, `leesStand` | `mail/planblok.mjs:82`, `mail/planblok.mjs:129`, `mail/planblok.mjs:154`, `mail/planblok.mjs:303`, `mail/planblok.mjs:271` |
| `reistijden` | `mail/planblok.mjs:236` |
