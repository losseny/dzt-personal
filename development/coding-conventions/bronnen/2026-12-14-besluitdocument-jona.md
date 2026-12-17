# Besluitdocument: coding conventions DZT, besluiten en open keuzes (14 december 2026)

- **Wat het is:** het document van Jona waarnaar de [mail](../mail/2026-12-14-coding-conventions-open-keuzes-jona.md) verwijst
- **Van:** Jona van der Kroon
- **Waar het origineel staat:** https://claude.ai/artifact/MVvKg8odq1f1bSF3c4dGjg (Claude had geen toegang)
- **Aangeleverd door:** Losseny, geplakt in de chat, 17 december 2026
- **Let op:** de nummers in dit document zijn **anders** dan in de mail vanaf 7. Tabellen hersteld door Claude; de woorden zijn ongewijzigd. De afsluitende delen over de
  bron en lege besluitkolommen zijn niet overgenomen.

## Doel

DZT krijgt vaste coding conventions voor Python, C# en PowerShell, zodat code van collega's en van Claude even leesbaar is. Een deel is al besloten. Veertien keuzes liggen nog open: de meeste bij Losseny, als eigenaar van Neryx en de DZT-productontwikkeling, en een paar bij Dennie.

## Al besloten

| Onderwerp | Besluit | Waarom | Datum |
|---|---|---|---|
| Bestaande afspraken | Er zijn nog geen DZT-afspraken; dit wordt het voorstel aan het team | Uitgangspunt | 2026-12-06 |
| Taal | Alles Engels: code, comments, docs, commitberichten | De meeste vakinformatie is Engelstalig. Domeintermen krijgen één vaste Engelse naam in een glossary (opname → recording) | 2026-12-06 |
| Folderstructuur | Geparkeerd, per project verschillend | Losseny kiest welke structuur hij wil toepassen | 2026-12-07 |
| Afdwingen | Teamafspraak: alle code via een pull request, niet mergen bij rode CI | Branch protection kan niet op het gratis GitHub-plan voor private repos | 2026-12-07 |
| Verschil tussen talen | Per taal eigen regels die Claude Code alleen laadt bij bestanden van die taal, een lint-hook per extensie en dezelfde tools in CI | De conventions botsen per taal (snake_case in Python, PascalCase in C#) | 2026-12-07 |
| Logs en AVG | Geen frames, kentekens of volledige RTSP-URL's in logs; IP-adressen maskeren | Afgeleid uit de AVG: camerabeelden van herkenbare personen zijn persoonsgegevens (art. 4(1), AP) | 2026-12-11 |
| Commits | Elke commit is één afgeronde, werkende stap; vaak pushen; pas een PR als het geheel werkt | git SubmittingPatches, Google eng-practices | 2026-12-14 |
| Review | De lead reviewt elke PR; bij afwezigheid een vaste vervanger | Google: reageer binnen één werkdag op een reviewverzoek | 2026-12-14 |
| PowerShell | Een script altijd eerst met -WhatIf draaien op een klantsysteem | Een fout filter raakt anders direct alle camera's | 2026-12-14 |
| TypeScript | Later. Eerst de bestaande eslint- en tsconfig-instellingen in chainlink en neryx-guardian lezen en Dennie vragen | Anders botsen nieuwe regels met wat er al draait | 2026-12-14 |

## Voorstel conventions (hoofdlijnen, nog niet bindend)

| Onderwerp | Voorstel |
|---|---|
| Leesbaarheid | Verwante code bij elkaar houden; een functie opknippen als hij echt verschillende dingen doet, niet om hem kort te maken (Ousterhout). Comments leggen uit waarom |
| Fouten | Alleen afvangen wat je kunt herstellen; try zo klein mogelijk; een vangnet alleen per item in een lus, bijvoorbeeld per camera |
| Logging | Niveau volgt de uitkomst: WARNING = onverwacht maar werkt nog, ERROR = mislukt. Nooit wachtwoorden, tokens of volledige RTSP-URL's loggen (OWASP) |
| Tests | Elke wijziging bevat tests. Gedrag testen via de publieke interface. Camera's en servers vervangen door een fake. Nooit tegen een klantsysteem testen |
| Commitberichten | Eerste regel max. 50 tekens in de gebiedende wijs, lege regel, dan waarom (git-documentatie) |
| Python | PEP 8 + PEP 257 via ruff 0.17.7 met een expliciete regelset; ruff format als enige formatter; type hints en Google-docstrings op publieke functies; logging zonder f-strings |
| C# | Microsoft-conventies via .editorconfig; Directory.Build.props met Nullable, EnforceCodeStyleInBuild en een gepinde AnalysisLevel; testproject X.Tests |
| PowerShell | Windows PowerShell 5.1 (MilestonePSTools werkt niet op 7); nooit wachtwoorden in platte tekst; SupportsShouldProcess zodat -WhatIf werkt; controle met PSScriptAnalyzer |
| Claude | Regels per taal in ~/.claude/rules/, een lint-hook na elke bewerking, een installatiescript en een handleiding (docs/setup.md) |

## Open keuzes

| # | Keuze | Opties | Voorstel en reden | Wie |
|---|---|---|---|---|
| 1 | Folderstructuur | Per project vrij, of een vast sjabloon per taal (Python src-layout; C# src/ + tests/ + Directory.Build.props) | Vast sjabloon voor nieuwe projecten, bestaande repos laten staan. pytest raadt de src-layout "strongly" aan | Losseny |
| 2 | Type checker Python | pyright of mypy | pyright: dezelfde engine als de VS Code-extensie (Pylance), dus editor en CI geven dezelfde meldingen. Risico: minder plugins dan mypy | Losseny |
| 3 | Regellengte Python | 88 (ruff-default) of 99 (PEP 8-maximum) | 88: geen extra config. 99 past lange regels beter, maar wijkt af van de default | Losseny |
| 4 | C#-solutionbestand | .slnx of .sln | .slnx voor nieuwe projecten: de CLI-default sinds .NET 10. .sln houden waar oudere tools het nodig hebben, zoals xprotect-privacy-guard (.NET Framework 4.7) | Losseny |
| 5 | Bestaande repos | Checks direct invoeren, of eerst alleen nieuwe projecten | Eerst nieuwe projecten. Direct invoeren maakt de CI in één keer rood; later per repo een opruim-PR | Losseny |
| 6 | Teamafspraak | Akkoord met "alles via PR, niet mergen bij rode CI"? | Ja; zonder deze afspraak kan CI een fout melden maar niets tegenhouden | Losseny |
| 7 | Bewaartermijn logs | Vast in de conventie, of per klant gelijk aan de beeldtermijn | Geen voorstel. De klant is meestal verwerkingsverantwoordelijke. De AP noemt geen vast getal, de EDPB "a few days" | Team |
| 8 | Tests: coverage en TDD | Een coverage-doel of niet; TDD verplicht of vrij | Geen bron schrijft een getal of TDD voor. Google gebruikt 60/75/90% als richtlijn en waarschuwt dat een doel een vinkje wordt | Losseny |
| 9 | C#-testtooling | Framework: xUnit, NUnit, MSTest of TUnit. Mocking: NSubstitute, FakeItEasy, Moq of eigen fakes | Microsoft beveelt geen framework aan. Moq stuurde in 4.20.0 (2023) gehashte e-mailadressen naar een clouddienst | Losseny |
| 10 | GitHub Team | Overwegen, geen harde eis: met Team worden review en groene CI afgedwongen; zonder Team blijft het een afspraak | Op Free kunnen protected branches, rulesets en CODEOWNERS niet bij private repos (docs.github.com). Kosten liggen bij Dennie | Dennie |
| 11 | Git-details | Conventional Commits ja of nee; squash of merge commit; maximale levensduur van een branch; wie de vaste vervanger als reviewer is | Conventional Commits alleen als we changelogs of versies automatiseren. DORA: branches leven uren tot hooguit een dag | Losseny |
| 12 | Credentials PowerShell | Opslag voor onbewaakte scripts: Connect-Vms-profiel, Export-Clixml, SecretStore, of het Windows-account van de taak | Alle opties zijn gekoppeld aan één gebruiker op één machine. Microsoft ontwikkelt SecretStore niet meer | Dennie |
| 13 | Woordenlijst | De voorgestelde Engelse termen bevestigen: recording_server, customer, site en de andere in docs/glossary.md | Alleen opname = recording is afgesproken. Eén vaste term per begrip voorkomt synoniemen in code en zoekopdrachten | Losseny |
| 14 | Docstrings in ruff | Ruff-regelgroep D (pydocstyle) aanzetten, of docstrings in review blijven controleren | Nu in review. Met D wordt een publieke functie zonder docstring rood in CI; strenger, maar in bestaande code veel meldingen tegelijk | Losseny |

## Volgende stappen

1. Losseny en Dennie vullen de besluiten in de tabel hierboven in.
2. De conventions-repo dzt-coding-conventions en de .github-repo komen in de DZT-GitHub als concept, met een handleiding om Claude te koppelen.
3. De conventions komen als één document in het DZT-portaal, zodat Claude ze via de kennisbank kan ophalen.
4. Een eerste nieuw project gebruikt de setup als proef, inclusief de lint-stap in CI.
5. TypeScript wordt opgepakt na het lezen van de bestaande eslint-instellingen en een gesprek met Dennie.
