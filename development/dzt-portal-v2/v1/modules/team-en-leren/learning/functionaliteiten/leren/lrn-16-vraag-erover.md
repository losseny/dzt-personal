# LRN-16 Vraag erover

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder een eigen stuk stelt de stagiair een vraag; het model antwoordt uit het stuk, zijn bronnen en de werkwijze van DZT. Eerdere vragen en antwoorden over dat stuk staan eronder.
- **Stand in v1:** aan; het model via de AI-route (`learning/stof.mjs:525-528`) `[gecontroleerd]`.
- **Wie:** alleen wie een profiel heeft, over zijn eigen stuk (`learning/routes.mjs:347`, `learning/routes.mjs:357-358`); de vragen ziet alleen hijzelf (RLS `zelf` op `learning.vraag`, `migraties/961-learning.sql:157-159`).
- **Schermen:** `#stuk/<id>`, kaart Vraag erover (`learning.js:666-678`).
- **Routes, functie of taak:** `POST /api/learning/:id/vraag` (`learning/routes.mjs:345-368`); `beantwoordVraag`, `vraagPrompt`, `keurAntwoord` (`learning/stof.mjs:482-542`).
- **Regels:**
  - De Idempotency-Key (uuid) is de sleutel van de rij; dezelfde sleutel geeft het eerdere antwoord, bij een ander stuk 409 (`learning/routes.mjs:348`, `learning/routes.mjs:355-356`). Geen bon (`server.mjs:1137`).
  - De vraag 2 tot 1000 tekens; hooguit 30 vragen per persoon per dag, geteld onder een slot per persoon (`learning/routes.mjs:351`, `learning/routes.mjs:359-361`, `learning/stof.mjs:473`).
  - Mee naar het model: het stuk, het DZT-profiel, de vraag en hooguit zes eerdere vragen over dit stuk; nooit het reflectie-antwoord of inleveringen (`learning/stof.mjs:478-508`, `learning/routes.mjs:362`).
  - Keuring: hooguit 600 woorden, Nederlands, geen link, wachtwoord of klantnaam, geen getal zonder bron tenzij het in de vraag stond; twee pogingen (`learning/stof.mjs:511-523`, `learning/stof.mjs:530-542`).
  - Model niet bereikbaar (login, limiet, geen CLI, AI uit): 503 en niets bewaard; een andere afkeuring wordt bewaard met een vaste zin en een code (`learning/routes.mjs:365-366`, `learning/stof.mjs:540-541`).
- **Gegevens:** schrijft `learning.vraag`; leest `learning.stuk`, `klant`.
- **Toets:** `learning/toets.mjs:371`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/learning/:id/vraag'` | `learning/routes.mjs:345` |
| `beantwoordVraag`, `vraagPrompt`, `keurAntwoord`, `echteVraag` | `learning/stof.mjs:530`, `learning/stof.mjs:482`, `learning/stof.mjs:511`, `learning/stof.mjs:525` |
| `vraagBlok`, `qa` | `learning.js:666`, `learning.js:678` |
