# VSL-16 Een tegengehouden notitie beoordelen

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een ingesproken notitie die gemarkeerd, niet verwerkt of privé bewaard is, kiest de maker Wissen, Vrijgeven of Privé bewaren. Vrijgeven maakt de notitie gedeeld, met de voorgestelde klant; dan pakken dossier en Notion hem op.
- **Stand in v1:** aan; geen flag (`server.mjs:958`). `[gecontroleerd]`.
- **Wie:** alleen de maker van de notitie (`n.gemaakt_door = ik.id`, `stemnotitie/routes.mjs:164-166`).
- **Schermen:** Command, de notitie in Notities: een rode kaart met de reden en de knoppen Wissen, Vrijgeven en Privé bewaren; Wissen en Vrijgeven vragen eerst bevestiging (`app.js:2099-2115`, `app.js:2268`).
- **Routes, functie of taak:** `POST /api/notities/:id/stem` met `actie` `wissen`, `vrijgeven` of `bewaren` (`stemnotitie/routes.mjs:163-186`); de server zet de route in een transactie met idempotentie (`server.mjs:1634-1635`).
- **Regels:**
  - De stemnotitie wordt vastgezet (`FOR UPDATE OF s`); een verwijderde notitie of een notitie van een ander geeft 404 (`stemnotitie/routes.mjs:164-166`).
  - Een andere actie dan de vier geeft 400 (`stemnotitie/routes.mjs:167`).
  - Wissen, vrijgeven en bewaren alleen bij status `gemarkeerd`, `review` of `bewaard`, anders 400 "deze notitie is al beoordeeld" (`stemnotitie/routes.mjs:175`).
  - Wissen: titel "Gewist", tekst leeg, privé, `verwijderd_op` gezet; `stem_notitie` op `gewist` met lege geheimen en lege `ruw`. Eerdere versies in `notitie_versie` blijven (`stemnotitie/routes.mjs:133-138`, `stemnotitie/routes.mjs:176`).
  - Bewaren: status `bewaard`; de notitie blijft privé (`stemnotitie/routes.mjs:177`).
  - Vrijgeven: de notitie gedeeld, de klant uit het voorstel als hij er nog geen had, `row_version` plus één; status `vrijgegeven` en het voorstel leeg (`stemnotitie/routes.mjs:178-182`).
  - Audit `stem.<actie>` met het notitie-id en de vorige status (`stemnotitie/routes.mjs:184`).
  - Na Wissen gaat het scherm naar `#notities`, anders wordt de notitie opnieuw getoond (`app.js:2104`).
- **Gegevens:** leest en schrijft `stem_notitie`, `notitie`; schrijft `audit_event`.
- **Toets:** `stemnotitie/toets.mjs:148` (vrijgeven, bewaren, wissen; een gepubliceerde notitie niet nog eens).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakStemRoutes`, `wis` | `stemnotitie/routes.mjs:161`, `stemnotitie/routes.mjs:134` |
| `stemKaart` | `app.js:2099` |
| Registratie | `server.mjs:958` |
