# ASS-01 De gezondheid van de assistent-API

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een toestel (de app van DZT OS) vraagt of de assistent-API draait. Het antwoord zegt `status: ok`, `mode: demo` en de versie.
- **Stand in v1:** aan; geen flag. De API bestaat alleen als `server.mjs` hem bij de start meegeeft (`server.mjs:1768`) en de route wordt afgehandeld vóór de identiteit van Command (`server.mjs:1316`). `[gecontroleerd]`.
- **Wie:** iedereen die het adres bereikt: de route staat vóór de keuring van de JWT (`assistent/api.mjs:172`, keuring pas op `assistent/api.mjs:176`). Wat Cloudflare Access ervoor doet, staat niet in de code `[alleen documentatie]` (`docs/dzt-os-api-status.md:86`, `docs/dzt-os-api-status.md:159`).
- **Schermen:** geen scherm in het portaal; de afnemer is de app van DZT OS buiten deze repo.
- **Routes, functie of taak:** `GET /api/assistant/v1/health` (`assistent/api.mjs:172`); het voorvoegsel staat in `PREFIX` (`assistent/api.mjs:14`), de versie in `VERSIE` (`assistent/api.mjs:15`).
- **Regels:** niet op de host `mijn.dztechnologies.dev` (`server.mjs:1316`, `server.mjs:356`); elk antwoord van de API krijgt `cache-control: no-store`, `nosniff` en een `x-request-id` (`assistent/api.mjs:167`).
- **Gegevens:** geen.
- **Toets:** `assistent/toets.mjs:41` (blok health).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verwerk`, de tak voor `/health` | `assistent/api.mjs:164`, `assistent/api.mjs:172` |
| Het doorsturen vanuit de server | `server.mjs:1316` |
