# Coding conventions: open keuzes voor Losseny (14 december 2026)

- **Wat het is:** twee mails van Jona aan Losseny over de eerste versie van de DZT coding conventions, met de keuzes die bij Losseny liggen (1 tot en met 10, later 13 en 14) en twee voor Dennie
- **Van / aan / cc:** van Jona van der Kroon; aan Losseny; cc Dennie
- **Datum en tijd:** maandag 14 december 2026: 14:57 (13:57 UTC) en 15:25 (14:25 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Coding conventions: open keuzes voor jou", thread-id `1a274d86a0eb65a0`; berichten `1a274d86a0eb65a0` en `1a274f2274a7987e`
- **Bijlagen:** geen; een link naar het besluitdocument (een Claude-artifact) en de repo `dz-technologies-dev/dzt-coding-conventions` (niet geopend)
- **Verwant:** geen eerder bestand in dzt-personal
- **Opgehaald door:** Claude, op verzoek van Losseny (*"haal mijn mails binnen van deze week"*), 15 december 2026
- **Waarom het hier staat:** twaalf keuzes liggen bij Losseny; er staat geen deadline in. Nummer 11 en 12 worden in de mails niet genoemd: [onbekend] wat dat is (*waarschijnlijk* de twee keuzes voor Dennie)

## De mail (letterlijk)

### 1. Jona, 14:57

Losseny,

De eerste versie van de DZT coding conventions staat in GitHub:
dz-technologies-dev/dzt-coding-conventions. Er staan regels in voor Python,
C# en PowerShell, de configs voor de linters, een gedeelde lint-check voor
CI en een handleiding om de regels aan je eigen Claude te koppelen. Elke
regel heeft een bron of staat als teamkeuze. Niets is nog bindend.

Een aantal keuzes ligt bij jou. Hieronder per keuze de korte versie, met
het voorstel uit het onderzoek erachter:

1. Folderstructuur: vrij per project of een vast sjabloon per taal.
Voorstel: vast sjabloon voor nieuwe projecten.
2. Type checker voor Python: pyright of mypy. Voorstel: pyright, omdat dat
dezelfde engine is als in VS Code.
3. Regellengte Python: 88 of 99. Voorstel: 88, de ruff-default.
4. C#-solutionbestand: .slnx of .sln. Voorstel: .slnx voor nieuwe projecten.
5. Bestaande repos zoals neryx: de checks meteen aanzetten, of eerst alleen
bij nieuwe projecten. Voorstel: eerst nieuwe projecten, anders wordt de CI
in één keer rood.
6. Akkoord met de afspraak "alles via een pull request, niet mergen bij
rode CI"?
7. Tests: een coverage-doel ja of nee, en TDD verplicht of vrij. Geen
enkele bron schrijft een getal of TDD voor, dus dit is echt een teamkeuze.
8. C#-testtooling: welk framework (xUnit, NUnit, MSTest) en welke
mockingbibliotheek. Moq had in 2023 een privacyprobleem, dus NSubstitute of
FakeItEasy ligt meer voor de hand.
9. Git: Conventional Commits ja of nee, squash of merge commit, hoe lang
een branch maximaal mag leven, en wie jou vervangt als reviewer als je er
niet bent.
10. Bewaartermijn van logs: een vaste termijn in de conventie, of per klant
gelijk aan de bewaartermijn van de beelden.

Dennie, voor jou liggen er twee:
- Of we GitHub Team overwegen. Het is geen harde eis: zonder Team blijft
het bij de afspraak "alles via een pull request". Met Team kunnen we review
afdwingen en een directe push naar main blokkeren, wat op het Free-plan bij
private repos niet kan.
- Waar we credentials opslaan voor PowerShell-scripts die onbewaakt
draaien. Elke optie die we vonden, is gekoppeld aan één Windows-gebruiker
op één machine.

Alles staat met onderbouwing in het besluitdocument. Daar kun je je besluit
per keuze in de laatste kolom invullen:
https://claude.ai/artifact/MVvKg8odq1f1bSF3c4dGjg#fafe2285-37c8

Als het makkelijker is, bespreken we het ook even kort samen.

[Handtekening weggelaten.]

[De link stond in de mail als Google-doorverwijzing; hier het doel van die link.]

### 2. Jona, 15:25

Losseny,

Na een extra review zijn er twee keuzes bijgekomen, ook in het
besluitdocument (nummer 13 en 14):

13. Woordenlijst: alleen opname = recording is afgesproken. Akkoord met de
andere voorgestelde termen, zoals recording_server, customer en site?
14. Docstrings: nu controleert de reviewer ze. Willen we dat ruff dat
afdwingt (regelgroep D)? Dan wordt een publieke functie zonder docstring
rood in de CI.

[Handtekening en geciteerde eerste mail weggelaten.]

## Vervolg: Dennie, 17 december 2026, 21:46 (20:46 UTC) (aan Losseny en Jona; bericht `1a285c19cb2af676`)

- **Gmail:** onderwerp "Re: Coding conventions: open keuzes voor jou", thread-id `1a274d86a0eb65a0`
- **Vastgelegd door:** Claude, 21 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal mijn mails op"*)
- **Weggelaten:** de handtekening van Dennie, en in het citaat de twee mails van Jona van 14 december 2026 (staan hierboven) met de handtekeningen. De link naar het besluitdocument stond alleen in die mails van Jona. Het citaat van het antwoord van Losseny (17 december 2026, 21:13) staat hieronder, omdat het nog niet in deze map lag

Geen mening haha
Whatever works for you guys

Geciteerd in deze mail, Losseny, 17 december 2026, 21:13 (letterlijk):

Hoi Jona,

Dit is een goed begin en met de tijd gaan we het steeds beter maken.
Hieronder staan mijn keuzes. De nummers in je mail en in het
besluitdocument zijn vanaf 7 anders, daarom zet ik het onderwerp erbij.
Waar het nog niet vaststaat, zeg ik dat.

- Mappenstructuur: hier kom ik op terug. Ik heb al een structuur in
gedachten, met een template voor TypeScript en een half werkende voor C#.
Het hangt ook af van de taal die we gaan gebruiken en die keuze moet ik nog
maken. TypeScript staat bij jou op later, dus gebruik mijn template dan als
begin.
- Type checker: akkoord met pyright.
- Regellengte Python: voorlopig 88, dat kan later nog veranderen.
- C#-solutionbestand: akkoord met .slnx voor nieuwe projecten.
- Bestaande repos: we gebruiken de regels meteen bij Neryx 2.0 en bij
nieuwe producten. De huidige Neryx laten we zoals die is.
- Pull requests: akkoord, alles via een pull request en niet mergen bij
rode CI. Een hotfix mag wel direct. Belangrijke features review ik zelf.
Hoe we het bij kleine taken doen, moet ik nog bekijken.
- Branches: we werken met main, develop, hotfixes en feat/XXXXX. Een feat
gaat naar develop en develop gaat pas naar main als ik akkoord geef. Een
hotfix gaat naar main en daarna ook naar develop, zodat hij bij de volgende
versie niet verdwijnt. Een branch verwijderen we niet, ook niet na het
mergen.
- Commits: Conventional Commits, ja, maar we hoeven dat nog niet streng te
controleren. Ik kies voor een merge commit in plaats van squash, omdat we
voor de WBSO moeten kunnen laten zien wat er per dag is gedaan.
- Tests: geen coverage-doel en TDD is niet verplicht. In het voorstel
staat dat elke wijziging tests bevat, dat wil ik aanpassen. We schrijven
geen tests om maar tests te hebben. Voor belangrijke en kritieke onderdelen
wil ik ze wel, zoals automatisch herstel.
- C#-tests: voorlopig xUnit met NSubstitute.
- Logs: 90 dagen voor technische logs, tenzij er met een klant iets anders
is afgesproken. Op opnames van onze sessies bij klanten kunnen
camerabeelden staan, dus die termijn moeten we apart uitzoeken.
- Woordenlijst: akkoord met recording_server, customer en site.
- Docstrings: de reviewer blijft ze controleren, dus ruff hoeft dat nog
niet af te dwingen.

Dennie, ik wil met branch protection gaan werken, zodat niemand per
ongeluk direct naar main of develop pusht. Bij private repos hebben we daar
GitHub Team voor nodig. Wat mij betreft is dat een goede reden om het te
nemen. Hoe kijk jij daarnaar?

Groet,
Losseny
