# NAR-08 Een fout per pagina vastleggen en opnieuw proberen

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** gaat het lezen of schrijven van één item mis, dan gaat de ronde door met het volgende item en komt de reden in de kolom
  `fout`. De volgende ronde probeert dat item opnieuw (NAR-07).
- **Stand in v1:** aan; geen flag.
- **Wie:** zie NAR-01.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de afvang in `archiveer` (`notion-archief/archiveer.mjs:144-149`).
- **Regels:**
  - De afvang omvat alles per item: de database, de blokken, het schrijven van de pagina, de verse lezing en de bestanden
    (`notion-archief/archiveer.mjs:112-144`).
  - De reden is de `code` van de fout (bijvoorbeeld `notion_404` of `notion_onbereikbaar` uit NAR-09), anders de melding, gekapt op 120
    tekens (`notion-archief/archiveer.mjs:148`).
  - Een nieuw item krijgt een rij met soort, ouder, titel, url, `gemaakt` en `bewerkt` leeg (`NULL`) (`notion-archief/archiveer.mjs:146`).
    Een bestaande rij houdt haar inhoud; alleen `fout` en `gelezen_op` veranderen (`notion-archief/archiveer.mjs:147`).
  - Telt mee in `tel.fouten` (`notion-archief/archiveer.mjs:145`).
  - Mislukt ook het schrijven van de fout, dan breekt de ronde af; daarvoor is geen afvang `[gecontroleerd]`
    (`notion-archief/archiveer.mjs:146-148`).
- **Gegevens:** schrijft `notion_archief.fout`.
- **Toets:** `notion-archief/toets.mjs:43`, `notion-archief/toets.mjs:67` (`notion_404` bewaard), `notion-archief/toets.mjs:74` (opnieuw
  geprobeerd).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Afvang per item | `notion-archief/archiveer.mjs:144` |
