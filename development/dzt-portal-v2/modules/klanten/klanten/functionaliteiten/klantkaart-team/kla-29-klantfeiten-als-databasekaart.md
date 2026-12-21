# KLA-29 Klantfeiten als databasekaart

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de feiten van een klant in korte regels voor de koppeling met Claude: integrator, contract (Care tot wanneer, of nee met de melding betaald werk, eerst akkoord), toegang op afstand (soort en ID), Milestone-versie, Care Plus tot, firmware, laatste contact, laatste onderhoud, open tickets en projecten. Wat niet bekend is, blijft "onbekend".
- **Stand in v1:** achter de flag `werk` (`klanten/team.mjs:66-69`, `klanten/team.mjs:209`). `[gecontroleerd]`.
- **Wie:** dezelfde toegang als KLA-27; toegang op afstand, Milestone, firmware en Care Plus alleen voor wie alles ziet (`klanten/team.mjs:205-206`, `klanten/team.mjs:215-217`, `klanten/team.mjs:233`).
- **Schermen:** geen scherm in het portaal. De teamkoppeling `klant_feiten` (`urenmcp/mcp.mjs:1400`, `urenmcp/mcp.mjs:437-440`) en de lokale koppeling `klant_feiten` (`mcp-tools.mjs:237-255`).
- **Routes, functie of taak:** `GET /api/werkklant/:id/feiten` (`klanten/team.mjs:208-239`); de tekst in `feitenTekst` (`klanten/feiten.mjs:10-33`); `compact` haalt lege velden uit een antwoord (`klanten/feiten.mjs:36-48`).
- **Regels:** Care uit een lopend contract van de klant of zijn integrator (`klanten/team.mjs:213-214`, `klanten/team.mjs:231`); toegang alleen soort en ID, nooit login of wachtwoord (`klanten/team.mjs:233`); de Milestone-versie alleen als "20xx Rn" letterlijk in de documentatie van een server of client staat (`klanten/team.mjs:226-227`); hooguit 5 firmwareversies (`klanten/team.mjs:234`); laatste onderhoud is het laatste gesloten werkitem met bron `terugkerend` of "onderhoud" in de titel (`klanten/team.mjs:218-219`); het laatste ticket en de open tickets voor een stagiair alleen de zijne (`klanten/team.mjs:220-222`); projecten lopend van alle (`klanten/team.mjs:223`). In de tekst: hooguit 8 open tickets, het laatste contact is de nieuwste van ticket en mail, de slotregel "Genoeg zo, of vragen hierover?" (`klanten/feiten.mjs:7`, `klanten/feiten.mjs:15-16`, `klanten/feiten.mjs:28`). De lokale koppeling voegt voor de eigenaar de datum van de laatste zakelijke mail toe (`mcp-tools.mjs:252-254`).
- **Gegevens:** leest `care_contract`, `projectdoc`, `project`, `licentie`, `werkitem`, `klant`.
- **Toets:** `urenmcp/toets.mjs:666-681`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkklant/:id/feiten'` | `klanten/team.mjs:208` |
| `feitenTekst`, `compact`, `SLOT` | `klanten/feiten.mjs:10`, `klanten/feiten.mjs:36`, `klanten/feiten.mjs:7` |
