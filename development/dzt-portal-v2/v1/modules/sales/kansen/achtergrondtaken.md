# Kansen: achtergrondtaken

**Module:** [Kansen](kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `webaanvraag` | regel (`achtergrond.mjs:41`) | `5 * 60e3` | Nieuwe aanvragen van neryx.io ophalen uit Cloudflare KV, keuren, in `web_aanvraag` zetten, één belletje per ronde (KNS-36) | `server.mjs:2213-2218`, `webaanvraag/aanvraag.mjs:58-97` |
| `opruimen` (deel) | niet nagegaan | `3600e3` | Wist rijen in `web_aanvraag_afgekeurd` ouder dan 100 dagen (de rest van de taak hoort bij andere modules) | `server.mjs:2208`, `achtergrond.mjs:274` |

Geen andere taak in deze module. De import van de Notion-Pipeline draait niet vanzelf: alleen met de hand (`scripts/sales-import.mjs`, KNS-25). Acquisitie heeft geen achtergrondtaak (`migraties/1065-acquisitie.sql:4`).
