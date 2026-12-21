# Neryx: Claude-token ingetrokken, AI-analyse en vragen werken niet sinds december 2026

- **Wat het is:** onderzoek naar de vraag van Mahir in SER-864 (21 december 2026, 14:05 UTC): *"ik kan via Neryx nu niets
  opvragen"* bij Henz, terwijl de agent op CCTV-SERVER draait.
- **Wie:** Losseny voerde de opdrachten uit op de productieserver (`administrator@100.64.0.2`, container `live-db-1`);
  Claude stelde ze op, las de uitvoer en de code (neryx, commit `c264a95`, 20 december 2026).
- **Wanneer:** 21 december 2026.
- **Stand:** oorzaak gevonden, **niet opgelost**. Er is niets veranderd.

## Gevonden [gecontroleerd]

1. **De agent bij Henz werkt.** Site `henz`: laatste meting 21 december 2026, 16:28 UTC, agentversie 0.7.0. `Henz AI` en
   `Henz Client` hebben nooit iets gestuurd (`last_agent_ingest_at` leeg); of dat zo hoort: [onbekend].
2. **Vragen via Neryx mislukken op de login van Claude.** Tabel `remote_runs` voor `henz`: elke vraag sinds 8 december 2026
   heeft status `failed` met `cli_error: Failed to authenticate: OAuth token revoked. Please log in again or contact your
   administrator.` Vijf vragen van Jona op 8 december 2026, een van Mahir op 21 december 2026 om 13:56 UTC (*"wat was de
   ram melding van Henz, hoeveel percentage en hoe vaak"*). De laatste geslaagde sessie was op 24 november 2026; op
   26 november 2026 brak een sessie af door een herstart van de server.
3. **De AI-analyse (First Mate AI) ligt plat sinds 3 december 2026.** Tabel `analysis_runs`: laatste run zonder fout
   3 december 2026, 09:44 UTC. Daarna elke run `cli_error` met fout `exit 1`, 120 tot 130 per dag, tot en met
   21 december 2026. De fouttekst noemt de token niet; dat het dezelfde oorzaak is, is bewezen met de test hieronder.
4. **Los daarvan:** in november 2026 2 tot 5 `parse_error` per dag in de AI-analyse (antwoord paste niet in het formaat,
   bijvoorbeeld `findings.1.evidence` geen lijst, of `why_line` langer dan een zin).

## Waarom (uit de code en de README)

- Vragen (`server/services/remote_claude_cli.py:1-2`) en de AI-analyse (`docs/dzt-internal/data-streams.md:59`) draaien
  beide `claude -p` in de container met `CLAUDE_CODE_OAUTH_TOKEN`.
- `README.md:73` van neryx: die token *"hangt nu aan het Max-abonnement van Amine"* en *"moet naar een Claude-account van
  DZT"*; `README.md:95`: Dennie regelt dat account. Amine is sinds 30 november 2026 weg. De token is vermoedelijk op
  3 december 2026 rond 09:44 UTC ingetrokken.

## Test, 21 december 2026 [gecontroleerd]

Losseny voerde uit in de server-container (`live-server-1`); de token zelf komt niet in beeld, alleen de lengte:

```
docker exec live-server-1 sh -c 'echo "tokenlengte: ${#CLAUDE_CODE_OAUTH_TOKEN}"; claude -p "Antwoord alleen met OK" --tools "" --output-format json; echo "exit: $?"'
```

Uitkomst: `tokenlengte: 108` (er staat een token); `"api_error_status":401`, `"api_error_type":"authentication_error"`,
`"result":"Failed to authenticate: OAuth token revoked. Please log in again or contact your administrator."`; `exit: 1`.
Dezelfde exitcode als in `analysis_runs`. Herhaal dezelfde test na het vervangen van de token: dan hoort er `OK` en
`exit: 0` te staan.

## Oplossing (volgens de README, niet getest)

1. Een Claude-account van DZT (volgens de README: Dennie; hij is weg van 21 december 2026 tot 4 januari 2027).
2. Met dat account `claude setup-token`; de token in de prod-`.env` als `CLAUDE_CODE_OAUTH_TOKEN`, en in de kluis onder
   `neryx-prod-env`.
3. De server herstarten; daarna een vraag stellen bij Henz en nagaan dat er weer runs met `outcome = ok` in
   `analysis_runs` komen.

## Opdrachten (op de productieserver, alleen lezen)

```
docker exec live-db-1 psql -U supportplus -d supportplus -c "SELECT name, last_agent_ingest_at, agent_version, collection_status_at FROM sites WHERE name ILIKE '%henz%';"
docker exec live-db-1 psql -U supportplus -d supportplus -c "SELECT r.started_at, r.operator, r.status, r.agent_version, r.command_count, left(r.error, 200) AS fout, left(r.prompt, 80) AS vraag FROM remote_runs r JOIN sites s ON s.id = r.site_id WHERE s.name = 'henz' ORDER BY r.started_at DESC LIMIT 10;"
docker exec live-db-1 psql -U supportplus -d supportplus -c "SELECT started_at::date AS dag, outcome, count(*) AS aantal, left(max(error), 120) AS voorbeeld_fout FROM analysis_runs WHERE started_at > '2026-11-20' GROUP BY 1, 2 ORDER BY 1, 2;" -c "SELECT max(started_at) FILTER (WHERE error IS NULL) AS laatste_zonder_fout, max(started_at) AS laatste_run FROM analysis_runs;"
```

## Open

- [ ] Besluit: wachten op Dennie (4 januari 2027) of nu een Claude-account van DZT regelen (Losseny).
- [x] Mahir antwoorden in SER-864: interne opmerking `4517` (21 december 2026, Mahir gemeld).
- [x] Mail aan Mahir en Jona (cc Dennie) met de vraag naar de inloggegevens van support@, waar de mail van Amine naartoe is
      omgeleid (gezegd door Losseny): verstuurd 21 december 2026 ([mail](mail/2026-12-21-claude-token-ingetrokken-concept.md)).
- [ ] Antwoord van Mahir of Jona over support@ afwachten; daarna inloggen op het Claude-account van Amine proberen, of toch
      een account van DZT (README van neryx: de token moet naar een Claude-account van DZT).
- [x] Nagaan of `exit 1` in de AI-analyse echt de ingetrokken token is: **ja**, getest op 21 december 2026 (zie "Test").
