# Coding conventions

**Repo:** `dz-technologies-dev/dzt-coding-conventions` op GitHub; niet in `~/Projects` (16 december 2026)

**Wat het is:** de afspraken over code bij DZT, opgesteld door Jona.

**Waarom dit bestand bestaat:** hier komt wat we over dit project bespreken: vragen, ideeën, besluiten en taken. De code en de
technische documentatie blijven in de repo.

## Open

- [ ] 1: mappenstructuur. Losseny komt erop terug zodra de taal gekozen is; er is een template voor TypeScript en een half werkende voor C#.
- [ ] 3, 8 en 9: voorlopig akkoord, niet definitief.
- [ ] 6: hoe kleine taken worden gereviewd.
- [ ] GitHub Team: nodig voor branch protection op private repos (mail van Jona); besluit bij Dennie.

## Besluiten

Losseny, 17 december 2026, op de [mail van Jona](mail/2026-12-14-coding-conventions-open-keuzes-jona.md) (zijn woorden, met de nummers uit de mail):

| # | Besluit |
|---|---|
| 1 | *"Ik heb al een mappen structuur in gedachte maar dat hangt ook een beetje vanaf welke taal we gebruiken [...] Wanneer ik heb besloten welke taal we waren gaan gebruiken kom hier op terug."* |
| 2 | akkoord (pyright) |
| 3 | *"akkoord denk ik, kan nu niet iets definitiefs zeggen hierop"* (88) |
| 4 | akkoord (.slnx) |
| 5 | *"ja gelijk op de neryx 2.0 en nieuwe producten"* |
| 6 | *"ja hotfixes mogen, we gaan wel branch protection werken en belangrijke features review ik en de kleine taken moet ik dan nog zien"* |
| 7 | *"test zijn niet per se verplicht. Je wilt niet tests gaan schrijven puur om tests te gaan schrijven. belangrijke en kritieke wil je wel een aantal tests voor schrijven, zoals automatisch herstel"* |
| 8 | *"akkoord, maar niet per se defintief voor nu"* (xUnit met NSubstitute, voorstel Claude) |
| 9 | *"akkoord maar dit kan nog meer worden en staat nu niet vast"* (Conventional Commits; merge commit in plaats van squash, vanwege de WBSO; branch hooguit een week; Jona vervangt bij kleine dingen; voorstel Claude) |
| 10 | *"ja 90 is goed"* (90 dagen, tenzij het contract iets anders zegt) |
| 13 | akkoord |
| 14 | akkoord (nog niet afdwingen met ruff) |

**Branches** (besluit Losseny, 17 december 2026): *"een branch mag je niet verwijderen. Dat blijft zo. Ook gaan we werken in master, develop, hotfixes, feat/XXXXX. feat
gaat naar develop en op mijn akkoord doen we develop naar master"*. De termijn van een week (voorstel Claude) staat niet meer in de mail.

Aangevuld door Losseny, 17 december 2026: *"ja voeg hotfix naar develop toe, bedoel hoofdbranch, rest klopt"*. Dus: een hotfix gaat naar main en daarna ook naar develop;
"master" is de hoofdbranch (`main`); Losseny is voor GitHub Team; de huidige Neryx blijft zoals die is.

Antwoord aan Jona, cc Dennie: **verstuurd** op 17 december 2026 (bericht `1a285a34a4047141`, thread `1a274d86a0eb65a0`), na akkoord van Losseny: *"ja verstuur hem, en dan de volgende mail"*. Wacht op Dennie over GitHub Team.

## Verschillen tussen de besluiten en het [besluitdocument](bronnen/2026-12-14-besluitdocument-jona.md) (Claude, 17 december 2026; nog te bespreken)

- Nummers vanaf 7 verschillen tussen de mail en het document: antwoorden met de naam van het onderwerp.
- Het document stelt voor *"Elke wijziging bevat tests"*; dat botst met het besluit van Losseny over tests.
- Conventional Commits: het document raadt ze alleen aan bij automatische changelogs of versies.
- Branch: het document noemt uren tot hooguit een dag (DORA); gekozen is een week.
- Logs: 90 dagen past bij technische logs. Opnames van sessies kunnen camerabeelden laten zien; die vallen mogelijk onder een kortere termijn [onbekend].
- TypeScript staat op "later"; Losseny heeft al een template.

## Al vastgelegd

- Mail: [open keuzes voor Losseny](mail/2026-12-14-coding-conventions-open-keuzes-jona.md); de keuzes staan als taak in [planning week 51](../../planning/2026/december/planning-week-51.md)

## Logboek

- **16 december 2026** (Losseny: *"alles wat we bespreken dat over die projecten gaan dan in development map"*; Claude schreef): startbestand.
- **17 december 2026** (besluiten Losseny; Claude schreef): keuzes 1 tot en met 10, 13 en 14.
