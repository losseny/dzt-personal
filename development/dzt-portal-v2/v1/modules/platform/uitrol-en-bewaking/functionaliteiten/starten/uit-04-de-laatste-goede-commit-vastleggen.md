# UIT-04 De laatste goede commit vastleggen

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na een start waarbij `/api/health` antwoordt, schrijft `herstart.mjs` de commit die draait onderaan `logs/laatste-goed.txt`. Terugrollen (UIT-10) gebruikt dat bestand.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; het proces zelf.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `herstart.mjs:71-86` en `legGoedVast` (`uitrol.mjs:70-77`).
- **Regels:**
  - De commit wordt voor de start gelezen en alleen als de werkmap schoon is (`git status --porcelain --untracked-files=no` geeft niets); zonder git gebeurt er niets (`herstart.mjs:72-75`).
  - Na de start: hooguit 60 pogingen met 2000 ms ertussen tot `/api/health` antwoordt; pas dan vastleggen (`herstart.mjs:81-84`).
  - Alleen een volledige hash van 40 tekens telt (`uitrol.mjs:71`).
  - Geen nieuwe regel als de laatste regel al met die commit begint (`uitrol.mjs:73`).
  - Een regel is de hash met de tijd; het bestand houdt de laatste 20 regels (`uitrol.mjs:74-76`).
- **Gegevens:** geen tabellen; `logs/laatste-goed.txt`.
- **Toets:** `uitrol-toets.mjs:46` (hooguit 20, alleen bij een andere commit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Lezen van de commit voor de start | `herstart.mjs:71-75` |
| Wachten op health en vastleggen | `herstart.mjs:79-86` |
| `legGoedVast` | `uitrol.mjs:70` |
