# ASS-03 Een sessie openen en sluiten

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de app van DZT OS opent een gesprekssessie en kan hem weer wissen. Een sessie verloopt na een termijn.
- **Stand in v1:** aan; demomodus (`mode: 'demo'`, `assistent/api.mjs:120`). `[gecontroleerd]`.
- **Wie:** zoals ASS-02; een sessie is van het account dat hem opende (`assistent/api.mjs:72`).
- **Schermen:** geen scherm in het portaal.
- **Routes, functie of taak:** `POST /api/assistant/v1/sessions` (`assistent/api.mjs:113-121`); `DELETE /api/assistant/v1/sessions/:id` (`assistent/api.mjs:122-123`).
- **Regels:**
  - De body mag alleen `device` (hooguit 64 tekens) bevatten (`assistent/api.mjs:38-39`, `assistent/api.mjs:114`).
  - Hooguit tien sessies per account; een nieuwe ruimt de oudste van dat account op (`assistent/api.mjs:21`, `assistent/api.mjs:115-117`).
  - Standaard 60 minuten geldig, instelbaar met `ASSISTANT_SESSION_TTL_MIN` (`assistent/api.mjs:58`, `assistent/api.mjs:198`).
  - Wissen van een onbekende, verlopen of andermans sessie geeft 404 (`assistent/api.mjs:72`, `assistent/api.mjs:123`); wissen haalt ook de voorstellen van die sessie weg (`assistent/api.mjs:71`).
  - Antwoord 201 met `session_id` (`ses_` plus willekeurige tekens), `status`, `mode` en `expires_at` (`assistent/api.mjs:37`, `assistent/api.mjs:118-120`); wissen geeft 204.
- **Gegevens:** alleen in het geheugen (`sessies`, `assistent/api.mjs:59`).
- **Toets:** `assistent/toets.mjs:56` (sessie), `assistent/toets.mjs:157` (sessie wissen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `route` (sessies), `wisSessie`, `sessieVan` | `assistent/api.mjs:113`, `assistent/api.mjs:71`, `assistent/api.mjs:72` |
