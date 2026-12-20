# SAM-10 Een publicatie terugdraaien

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gepubliceerde aanvraag gaat terug met een revert van de samenvoeging in de productiemap; de stand wordt `teruggedraaid`.
- **Stand in v1:** gebouwd; de opdracht vraagt de vlag niet en geen uitrolvenster (`scripts/codex.mjs:86-92`). `[gecontroleerd]`.
- **Wie:** wie het script draait; `AGENTS.md:116` zegt "voor iedereen". Geen controle op `DZT_AGENT`.
- **Schermen:** geen scherm; `npm run codex -- terug <id>` (`scripts/codex.mjs:7`).
- **Routes, functie of taak:** `scripts/codex.mjs:86-92` (module uitrol-en-bewaking).
- **Regels:** alleen een aanvraag in de stand `gepubliceerd` met een `merge_sha` (`scripts/codex.mjs:88`). De productiemap moet schoon op `module-1-uren` staan (`scripts/codex.mjs:89`). Na de revert zet hij `stand` en `teruggedraaid_op` (`scripts/codex.mjs:90-91`). Er is geen controle van `/api/health` na het terugdraaien.
- **Gegevens:** schrijft `codex_publicatie`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht `terug` | `scripts/codex.mjs:86` |
