# VND-56 Potlood en Plan in agenda

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één item in de eigen primaire agenda zetten of weghalen: onder voorbehoud (potlood, ook een getimed werkblok) of als gewoon item op de klik van de eigenaar (Plan in agenda). Zonder genodigden en zonder meldingen.
- **Stand in v1:** aan, als de potlood-koppeling er is (`agenda.mjs:148-211`). De schrijvers zijn DZT Mail en de ketens (`server.mjs:1723`, `mail/notion-todo.mjs:377`).
- **Wie:** de medewerker met een potlood-koppeling.
- **Schermen:** geen in deze module.
- **Routes, functie of taak:** `maakPotlood` met `zet`, `plan`, `weg` en `vanOns` (`agenda.mjs:148-211`); `potloodId` (`agenda.mjs:147`).
- **Regels:**
  - Een vaste id uit de markering: een tweede poging maakt geen tweede item (409 = bestaat) (`agenda.mjs:141-147`, `agenda.mjs:155`).
  - Altijd teruglezen (`agenda.mjs:181-182`, `agenda.mjs:195-196`).
  - Weg alleen zolang het item onveranderd van ons is: onder voorbehoud, zonder genodigden, dezelfde dag, niet verzet en niet bewerkt; anders `al_aangepast` (`agenda.mjs:199-208`).
  - 403 door een ontbrekende toestemming is meteen nee; 429 en andere 403's onzeker (`agenda.mjs:156-162`).
- **Gegevens:** de Google-agenda; geen tabel.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `potloodId`, `maakPotlood` | `agenda.mjs:147-211` |
