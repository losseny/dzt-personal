# PRV-29 Rapporten lezen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in Groei een kaart met de week- en maandrapporten; een tik opent het rapport. Een mislukt rapport staat er met zijn code.
- **Stand in v1:** achter de flag `cc.groei` (false); de route geeft ook of `groei.rapport` aan staat (`groei/rapport.mjs:256`). Zonder
  rapporten en met `groei.rapport` uit verdwijnt de kaart (`app.js:9700`).
- **Wie:** de eigenaar; dezelfde poort als Groei (`server.mjs:991`).
- **Schermen:** Command `#groei`, de kaart Je rapporten (`grRapportKaart`, `app.js:9696-9708`), het venster (`grRapportVenster`,
  `app.js:9693-9695`); `#groei/rapport` opent het nieuwste (`app.js:9802`, `app.js:9806`).
- **Routes, functie of taak:** `GET /api/groeirapport` (`groei/rapport.mjs:249-258`).
- **Regels:**
  - Nieuwste eerst, hooguit 30 (`groei/rapport.mjs:254-255`); het scherm toont er hooguit acht (`app.js:9701`).
  - Lezen met de context `groei.owner_id` (`groei/rapport.mjs:95-105`).
  - De agent kan er niet bij: de route staat niet in `AGENT_ROUTES` (`server.mjs:380`); hij staat ook niet in `AGENT_NOOIT`
    (`server.mjs:392`).
- **Gegevens:** leest `personal_groei.rapport`.
- **Toets:** geen toets gevonden voor de route.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakRapportRoutes` | `groei/rapport.mjs:249` |
| `grRapportKaart`, `grRapportVenster`, `grRapportTekst` | `app.js:9696`, `9693`, `9681` |
