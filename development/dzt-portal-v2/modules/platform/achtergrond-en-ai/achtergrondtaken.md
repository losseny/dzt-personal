# Achtergrond en AI: achtergrondtaken

**Module:** [Achtergrond en AI](achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module levert het register waar alle taken van de server doorheen lopen (ACH-01 tot en met ACH-12). Hieronder alleen de taken waarvan de ronde in de bronbestanden van deze module staat. De volledige lijst staat in [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `privacyfilter` | regel | `10 * 60e3` | De stand van het filter lezen en de namenlijst verversen; ook één ronde bij de start, voor de eerste aanroep van het model (ACH-26) | `server.mjs:1746-1747`, `privacyfilter.mjs:237-247`, soort `achtergrond.mjs:47` |
| `ai-route` | regel | `10 * 60e3` | De stand van de AI-route en de sleutels lezen; ook één ronde bij de start (ACH-16) | `server.mjs:1749-1750`, `ai-route.mjs:114-131`, soort `achtergrond.mjs:47` |
| `opruimen` | regel | `3600e3` | Oude bonnen, verlopen sessies, oude foute inlogpogingen en oude afgekeurde webaanvragen wissen (ACH-14); dezelfde ronde ruimt ook voor een andere module op | `server.mjs:2208`, `achtergrond.mjs:270-276`, soort `achtergrond.mjs:43` |
| `mail-weging` (alleen de stap push) | ai | `60_000` | De stap `pushRonde` stuurt de vraag-push (ACH-32); de uitkomst van de hele ronde komt uit `wegingStand` (ACH-12). De andere stappen horen bij de modules van mail | `server.mjs:1896`, `server.mjs:1907-1908`, `server.mjs:1915`, soort `achtergrond.mjs:39` |

Timers van de module die niet als taak in het register staan:

| Timer | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|
| Het bewaren van de stand | `60e3` | Schrijft de stand van alle taken naar `instelling` als er iets veranderde (ACH-06) | `achtergrond.mjs:226` |
| De eerste ronde van een taak met een lang interval | `eerste`, standaard `60e3` na het aanmelden | Start de ronde als de laatste poging ouder is dan het interval (ACH-01) | `achtergrond.mjs:196` |
| De wekker per ronde | `maxRonde(elk)`, standaard het grootste van drie intervallen en een uur | Maakt van een ronde die niet eindigt een fout `time_out` (ACH-02) | `achtergrond.mjs:155-157` |

Namen in `SOORT` zonder eigen `elke`: `feedback-indeling` en `feedback-ronde` komen binnen via `legVast` (`achtergrond.mjs:48`, ACH-08). De inventaris toont ook taaknamen uit het toetsblok van `achtergrond.mjs` (bijvoorbeeld `stil`, `klem`, `gewekt`); die bestaan alleen in de toets (`achtergrond.mjs:278-509`).
