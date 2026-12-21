# SAM-12 Een release note schrijven

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na een uitrol die een gebruiker merkt, legt wie uitrolt één release note vast: een titel, één tot acht punten, voor het team of alleen voor de eigenaar, met eventueel de id's van de feedbackmeldingen die de uitrol oplost. De note krijgt een versienummer `jjjj.mm.dd.n`.
- **Stand in v1:** aan; geen vlag (`releases/release.mjs:14-25`, `releases/releases.mjs:50-65`). `[gecontroleerd]`.
- **Wie:** wie het script op de server draait; het opent de database met de eigenaarsrol (`releases/release.mjs:12`). De rol van de app heeft alleen leesrecht op `release` (`migraties/1199-releases.sql:33-35`).
- **Schermen:** geen scherm; `node releases/release.mjs nieuw --titel "…" --punt "…" [--punt "…"] [--voor eigenaar] [--feedback 18,21]` (`releases/release.mjs:4`).
- **Routes, functie of taak:** `releases/release.mjs:14-25` roept `nieuweRelease` aan (`releases/releases.mjs:50-65`).
- **Regels:** de titel telt 3 tot 120 tekens; er zijn 1 tot 8 punten van elk 3 tot 400 tekens (`releases/releases.mjs:51-52`; de tabel bewaakt titel en aantal punten ook, `migraties/1199-releases.sql:13-14`). `voor` is `team` of `eigenaar`, standaard `team`; `feedback` is een lijst geldige id's (`releases/releases.mjs:53`, `releases/release.mjs:15`). Een note voor het team mag geen klantnaam bevatten: de titel en de punten gaan door `klantInTekst`, die de eerste klantnaam van vier tekens of meer vindt die als heel woord in de tekst staat; dan volgt 400 (`releases/releases.mjs:54-56`, `hulp.mjs:26-30`). Voor `eigenaar` is die controle er niet (`releases/releases.mjs:54`). De versie is de datum van vandaag in `Europe/Amsterdam` met het aantal releases van die dag plus één; is dat nummer bezet, dan probeert hij de volgende, tot tien pogingen, daarna 409 (`releases/releases.mjs:57-64`; `versie` is uniek met een vast patroon, `migraties/1199-releases.sql:11`). Een optie zonder waarde of een onbekende optie stopt het script met een fout (`releases/release.mjs:18`, `releases/release.mjs:23`). Of de feedback-id's bestaan, controleert de code niet. Geen audit.
- **Gegevens:** schrijft `release`; leest `klant`.
- **Toets:** `releases/toets.mjs:30-44`.
- **Zekerheid:** `[gecontroleerd]`. Of er na elke uitrol een note is geschreven, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht `nieuw` | `releases/release.mjs:14` |
| `nieuweRelease` | `releases/releases.mjs:50` |
| `klantInTekst` | `hulp.mjs:26` |
| De tabel `release` | `migraties/1199-releases.sql:9-17` |
