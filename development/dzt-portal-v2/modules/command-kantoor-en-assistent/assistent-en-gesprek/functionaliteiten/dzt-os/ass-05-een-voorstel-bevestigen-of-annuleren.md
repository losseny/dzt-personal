# ASS-05 Een voorstel bevestigen of annuleren

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een voorstel uit een demo-antwoord (bijvoorbeeld een concept) kan de gebruiker bevestigen of annuleren. Bevestigen legt alleen een auditregel in het geheugen vast; er gaat niets naar buiten.
- **Stand in v1:** aan, demo: het effect is de tekst `DEMO: vastgelegd, niets verzonden.` (`assistent/api.mjs:155`). `[gecontroleerd]`.
- **Wie:** zoals ASS-02; alleen het eigen voorstel in een bestaande sessie (`assistent/api.mjs:144`).
- **Schermen:** geen scherm in het portaal.
- **Routes, functie of taak:** `POST /api/assistant/v1/proposals/:id/confirm` en `POST /api/assistant/v1/proposals/:id/cancel` (`assistent/api.mjs:137-159`).
- **Regels:**
  - Bevestigen vraagt een `Idempotency-Key` van 8 tot 100 zichtbare tekens, anders 400 (`assistent/api.mjs:46`, `assistent/api.mjs:139-140`).
  - Onbekend, van een ander, uit een gewiste sessie of met een andere `session_id` in de body: 404 (`assistent/api.mjs:144`).
  - Annuleren na bevestigen: 409 (`assistent/api.mjs:146`).
  - Een voorstel van klasse `WRITE` wordt nooit bevestigd: 403 (`assistent/api.mjs:150`).
  - Geannuleerd: 409; al bevestigd met een andere sleutel: 409; met dezelfde sleutel hetzelfde antwoord (`assistent/api.mjs:151-152`).
  - Verlopen: 410 (`assistent/api.mjs:153`).
  - De auditregel heeft tijd, e-mail, voorstel-id, klasse en uitkomst, geen inhoud; hooguit 1000 regels in het geheugen (`assistent/api.mjs:22`, `assistent/api.mjs:61`, `assistent/api.mjs:156-157`). De lijst is alleen te lezen via `verwerk.audit` (`assistent/api.mjs:188`); er is geen route die hem toont.
- **Gegevens:** alleen in het geheugen; een herstart wist alles (`assistent/api.mjs:6`).
- **Toets:** `assistent/toets.mjs:104` (voorstellen), `assistent/toets.mjs:135` (WRITE staat uit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tak `proposals` in `route` | `assistent/api.mjs:137` |
| `auditlog`, `verwerk.audit` | `assistent/api.mjs:61`, `assistent/api.mjs:188` |
