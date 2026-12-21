# MLW-03 Werkitems uit de weging

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de weging levert per mail wat er moet gebeuren: antwoorden, een afspraak, iets doen of iets documenteren. De code keurt elk item en zet het als werkitem in de werklijst. Een open item van dezelfde soort volgt het nieuwste bericht.
- **Stand in v1:** aan zodra de weegronde draait (MLW-01). Het scherm van de werklijst staat in mail-kern. `[gecontroleerd]`.
- **Wie:** geen gebruiker; onderdeel van de weegronde.
- **Schermen:** de werklijst in Command (module mail-kern).
- **Routes, functie of taak:** `keurWerk` (`mail/weging.mjs:264-299`); het schrijven in `weegRonde` (`mail/weging.mjs:489-514`); `zelfdeUitnodiging` (`mail/weging.mjs:306-313`); het SQL-stuk `ITEM_BEANTWOORD` (`mail/weging.mjs:38-46`).
- **Regels:**
  - Niets bij privé, spam of als de vaste privétoets aanslaat (`mail/weging.mjs:266`). Elke soort hooguit één keer; hooguit acht items uit het antwoord (`mail/weging.mjs:270-272`).
  - Antwoorden alleen met een gekeurde vraag aan hem (`mail/weging.mjs:273`); een gekeurde vraag aan hem geeft altijd een item antwoorden (`mail/weging.mjs:297`).
  - Afspraak alleen met een letterlijke zin van 8 tot 300 tekens, op één regel, zonder link, uit het nieuwste of een eerder nog niet gewogen bericht, met de afzender van dat bericht (`mail/weging.mjs:274-283`).
  - Doen alleen als hij bedoeld is, titel minstens drie tekens; minuten alleen 15, 30, 60, 120 of 240 (`mail/weging.mjs:284-288`).
  - Documenteren: 10 tot 200 tekens, geen getal van twee of meer cijfers dat niet in de mail staat, geen bedrag van buiten de mail, geen @ (`mail/weging.mjs:289-292`).
  - Bij het schrijven: een open antwoord- of afspraakitem van een oudere versie dat al beantwoord is, gaat op `verstuurd` (`mail/weging.mjs:490-491`, `mail/weging.mjs:38-46`). Een open item van dezelfde soort en dezelfde afzender krijgt de nieuwe versie en tekst (`mail/weging.mjs:497-502`). Een onaangeroerd Opvolgen-item van de stil-ronde maakt plaats voor een Doen-item (`mail/weging.mjs:504`). Geen tweede open item van dezelfde soort (`mail/weging.mjs:505-507`). Een eigen item van dezelfde soort krijgt bron `ai` (`mail/weging.mjs:509`).
  - Een update van dezelfde uitnodiging (zelfde onderwerp en afzender in een ander gesprek met een open item) geeft geen nieuwe items (`mail/weging.mjs:306-313`, `mail/weging.mjs:492`).
  - Faalt een stap, dan gaat `werk_gekeurd` terug op false zodat de items een volgende ronde alsnog komen (`mail/weging.mjs:511-514`).
- **Gegevens:** leest en schrijft `mail_werkitem`; leest `mail_messages`, `mail_threads`; schrijft `mail_weging.werk_gekeurd`.
- **Toets:** `mail/toets.mjs:708` (werkitems gekeurd, `mail/toets.mjs:725-728`); `mail/toets.mjs:2088` (items volgen het gesprek); `mail/toets.mjs:2821` (beantwoord).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurWerk`, `zelfdeUitnodiging`, `ITEM_BEANTWOORD` | `mail/weging.mjs:264`, `mail/weging.mjs:306`, `mail/weging.mjs:38` |
| Het schrijven van werkitems in de ronde | `mail/weging.mjs:489` |
