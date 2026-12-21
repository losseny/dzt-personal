# VSL-26 De iPhone-opdracht Idee

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een opdracht in de app Opdrachten (Shortcuts) neemt audio op of neemt een gedeelde opname uit Dictafoon, zet die om naar AIFF en stuurt hem naar `POST /api/idee` met de koppen van Cloudflare Access en de toestelsleutel; daarna de melding "Idee verstuurd" (`docs/idee-iphone.md:60-86`).
- **Stand in v1:** alleen documentatie: de opdracht staat niet in de repo, alleen de handleiding. De namen van de knoppen zijn volgens de handleiding niet op een toestel nagekeken (`docs/idee-iphone.md:62`). `[alleen documentatie]`.
- **Wie:** de gebruiker van de iPhone met een sleutel uit VSL-25.
- **Schermen:** de iPhone (geen scherm in het portaal).
- **Routes, functie of taak:** `POST /api/idee` (VSL-21).
- **Regels:** volgens de handleiding: de stap Codeer media op AIFF, omdat het portaal alleen AIFF en WAV leest (`docs/idee-iphone.md:71-72`; in de code `idee/kern.mjs:36`); hetzelfde Cloudflare-servicetoken als het seintje, met het pad `api/idee` erbij (`docs/idee-iphone.md:33-39`); bij een fout de teksten "te groot", "alleen AIFF of WAV" of "onbekend" (`docs/idee-iphone.md:90-95`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[alleen documentatie]`; de foutteksten "te groot" en "alleen AIFF of WAV" staan in de code (`idee/routes.mjs:46`, `idee/kern.mjs:36`) `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Handleiding | `docs/idee-iphone.md:1-125` |
