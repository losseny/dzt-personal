# HOM-17 Het mailgesprek in het blad lezen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** In het blad van een zaak staan de berichten van het gesprek, alleen lezen, het nieuwste open, met eerdere berichten en handtekening ingeklapt.
- **Stand in v1:** aan (`portaal/portaal.js:1058-1073`). `[gecontroleerd]`.
- **Wie:** De eigenaar; het commentaar zegt dat de server de route voor ieder ander weigert (`portaal/portaal.js:1056-1057`).
- **Schermen:** Het blad van HOM-16.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/v1/threads/:id` en laadt `/mailweergave.js` (`portaal/portaal.js:1062-1063`).
- **Regels:** Alles gaat als tekst in het scherm, nooit als HTML (`portaal/portaal.js:1065-1066`). Laadt `/mailweergave.js` niet, dan staat de hele tekst als één stuk en probeert het scherm het de volgende keer opnieuw (`portaal/portaal.js:1062`, `portaal/portaal.js:1070`). Meldt de route meer berichten of een afgekapte tekst, dan staat dat erbij (`portaal/portaal.js:1067`, `portaal/portaal.js:1071`). Een 404 geeft de tekst dat het gesprek er niet meer is (`portaal/portaal.js:1072`).
- **Gegevens:** Leest via de mailmodule; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `gesprekIn` | `portaal/portaal.js:1059` |
