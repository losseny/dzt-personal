# Inventaris van v1

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Elke lijst noemt bovenaan zijn eigen patroon en wat hij daardoor kan missen.

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

| Lijst | Wat | Aantal op het meetpunt |
|---|---|---|
| [modules.md](modules.md) | mappen en losse bestanden, met regels, routes, tabellen, taken, flags en toetsen per map | 92 mappen, 109 losse bestanden, 1286 bestanden |
| [routes/](routes/routes.md) | elke route met bestand en regel, een bestand per map | 751 |
| [tabellen/](tabellen/tabellen.md) | elke tabel, de migratie die hem maakt en wie hem gebruikt | 349 |
| [achtergrondtaken.md](achtergrondtaken.md) | elke taak met soort (regel of AI), interval en plek | 97 aanroepen, 93 namen |
| [vlaggen.md](vlaggen.md) | feature flags uit de migraties en de code | 138 |
| [rechten.md](rechten.md) | permissies per rol uit de migraties | 39 |
| [schermen.md](schermen.md) | pagina's, paden, service workers | 26 pagina's, 79 paden |
| [mcp-tools.md](mcp-tools.md) | de tools van de koppeling met Claude | 109 |
| [extern.md](extern.md) | externe adressen in de code | 46 hosts |
| [toetsen.md](toetsen.md) | toetsbestanden en of ze in de keten staan | 148 |

Opnieuw maken en de werkwijze: [../aanpak/aanpak.md](../aanpak/aanpak.md).
