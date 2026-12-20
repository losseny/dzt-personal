# SRV-26 Wie ben ik en wat mag ik zien

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke schil vraagt bij het starten wie er is aangemeld. Het antwoord bevat het account, de permissies en een reeks velden die zeggen welke onderdelen het menu mag tonen.
- **Stand in v1:** aan.
- **Wie:** iedereen met een actief account; ook de koppeling en de rollen met een eigen slot (de route staat in al hun lijsten, `server.mjs:327-380`, behalve `KANTOORSCHERM_ROUTES`).
- **Schermen:** alle schillen (Command, portaal, Uren-app, Werk, Learning, Sales, Marketing, Mijn DZT); niet per schil nagelopen.
- **Routes, functie of taak:** `GET /api/ik` (`server.mjs:654-678`).
- **Regels:**
  - Altijd: `id`, `email`, `naam`, `rol`, `sessie`, de gesorteerde `permissies` en `schrijver` (`portaal` of `linear`, naar de vlag `SCHRIJVER_VLAG`) (`server.mjs:654`, `server.mjs:677`).
  - Alleen voor de eigenaar, elk naar een eigen vlag: `fit`, `opvolgen`, `verbouwing`, `groei` met `leren`, `boardTips`, `content`, `financien`, `learning` (`server.mjs:656-673`). De vlaggen zelf horen bij de modules.
  - Alleen voor de eigenaar en niet voor de koppeling: `offboarding` en `command` (`server.mjs:669`); `homeDagproef` met de vlag `home.dagproef.account:<id>` (`server.mjs:672`).
  - `portaal_offline`: de vlag `portaal.offline` staat aan en het is de eigenaar, of `portaal.offline.team` staat aan, of `portaal.offline.account:<id>` staat aan (`server.mjs:664`).
  - `kansen`: niet de eigenaar, niet de koppeling, met `deal.lezen` en de vlag `sales.eigen_pipeline` (`server.mjs:666`).
  - `vraagdzt`, `teambord`, `marketing`, `watchtower`: naar een functie van de betreffende module (`server.mjs:655`, `server.mjs:667-668`, `server.mjs:675`).
  - `start`: de startdatum uit `learning.profiel`, niet voor de koppeling; een fout geeft `null` (`server.mjs:678`).
- **Gegevens:** leest `feature_flag` en `learning.profiel`.
- **Toets:** `toets.mjs:229-258`.
- **Zekerheid:** `[gecontroleerd]`. `isFitEigenaar` toetst de permissie `cc.eigenaar` en het e-mailadres (`fit/routes.mjs:17`). Wat `magVraag`, `bordAan`, `magMarketing` en `jedag.magTeam` toetsen is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ik'` | `server.mjs:654` |
