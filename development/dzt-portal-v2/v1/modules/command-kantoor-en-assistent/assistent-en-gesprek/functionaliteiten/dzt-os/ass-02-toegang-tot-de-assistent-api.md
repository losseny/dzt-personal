# ASS-02 Toegang tot de assistent-API: Access, allowlist en herkomst

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke aanroep van de assistent-API (behalve health) wordt eerst gekeurd: een geldige Access-JWT, een adres op de allowlist en geen vreemde herkomst. Fouten krijgen een vaste vorm met code, tekst voor de gebruiker, of opnieuw proberen zin heeft en een request-id.
- **Stand in v1:** aan; geen flag. `[gecontroleerd]`.
- **Wie:** wie in `ASSISTANT_ALLOWED_EMAILS` staat; zonder die instelling alleen de eigenaar, leeg gezet niemand (`assistent/api.mjs:194-197`, `server.mjs:1768`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `verwerk` voor alles onder `/api/assistant/v1` (`assistent/api.mjs:164-187`); de JWT-keuring is `maakAccessCheck` uit `access.mjs` met de AUD uit `CF_ACCESS_AUD` of `config.aud` (`server.mjs:1768`).
- **Regels:**
  - Een `Origin` die niet bij de host past geeft 403 (`assistent/api.mjs:174-175`).
  - Geen e-mail uit de JWT: 401; kan de keuring de sleutels niet bereiken: 503 (`assistent/api.mjs:176-177`).
  - Niet op de allowlist: 403 (`assistent/api.mjs:178`).
  - Een lokale eigenaar, een Google-sessie of een servicetoken tellen niet (`assistent/api.mjs:3-4`); de API zit vóór de identiteit van Command (`server.mjs:1315-1316`).
  - Een body hooguit 16 KB (`assistent/api.mjs:17`, `assistent/api.mjs:76-79`); alleen `application/json` (`assistent/api.mjs:82`); de velden worden met zod gekeurd en een onbekend veld is 400 (`assistent/api.mjs:38-46`, `assistent/api.mjs:85`).
  - De foutcodes en hun HTTP-status staan vast in `MELDING` en `STATUS` (`assistent/api.mjs:24-33`); een onverwachte fout wordt 500 en alleen de foutcode komt in het log (`assistent/api.mjs:183-185`).
  - Bij elke aanroep worden verlopen sessies opgeruimd (`assistent/api.mjs:66-71`, `assistent/api.mjs:179`).
- **Gegevens:** geen tabel; alles in het geheugen (`assistent/api.mjs:6`).
- **Toets:** `assistent/toets.mjs:44` (auth), `assistent/toets.mjs:63` (misvormd), `assistent/toets.mjs:165` (foutvorm en instellingen); `assistent/toets-briefing.mjs:136` (de route met Origin).
- **Zekerheid:** `[gecontroleerd]` voor de code; welke adressen in productie op de allowlist staan is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verwerk`, `leesBody`, `keurBody` | `assistent/api.mjs:164`, `assistent/api.mjs:75`, `assistent/api.mjs:85` |
| `instellingen` (allowlist en termijnen) | `assistent/api.mjs:196` |
| Aanmaken bij de start | `server.mjs:1768` |
