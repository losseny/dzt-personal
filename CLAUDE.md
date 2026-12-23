# CLAUDE.md — dzt-personal

Werkregels voor Claude in deze map. Opgesteld op 6 december 2026 op verzoek van Losseny ("ja maak ze maar, ook git init"),
op basis van de afspraken uit de sessies van 3 tot en met 6 december 2026.

## 1. Doel

De eigen werkmap van Losseny bij DZ Technologies: **klantwerk, eigen taken, mail, overleg en planning**. Lokaal, met een
git-repo **zonder remote** (sinds 6 december 2026), zodat er een geschiedenis is.

**Afbakening** (besluit Losseny, 4 december 2026): de roadmap van de eigen software (Neryx, portaal, docs) en de
WBSO-onderbouwing staan in `~/Projects/roadmap` (eigen CLAUDE.md en skills). Klantwerk en eigen taken horen hier, niet
daar. Concepten van mails over de WBSO aan Dennie of SubVice staan wel hier, in `wbso/`.

## 2. Indeling

**Begin bij [INDEX.md](INDEX.md)**: daar staat per klant en onderwerp welk bestand je nodig hebt.

| Waar | Wat |
|---|---|
| `INDEX.md` | Waar vind ik wat. Bijwerken bij elke nieuwe map of elk nieuw dossier |
| `klanten/<klant>/<klant>.md` | Het begin van het dossier: stand, open acties, en waar de rest staat (voorbeeld: `klanten/my-sherpa/my-sherpa.md`) |
| `klanten/<klant>/<klus>/` | Bij een grote klus: een map per klus, met een bestand per onderwerp (opdracht, verkenning, plan); vervangen plannen in `eerdere-plannen/` |
| `klanten/<klant>/logboek.md` | Het logboek, zodra het dossier is opgesplitst; daarvoor onderaan het dossier |
| `klanten/<klant>/mail/JJJJ-MM-DD-onderwerp.md` | Een mail, letterlijk (datum = datum van de mail) |
| `klanten/<klant>/bronnen/JJJJ-MM-DD-onderwerp.md` | Andere bronnen, letterlijk: WhatsApp, geplakte tekst, ticketopmerkingen die Losseny doorgaf |
| `klanten/<klant>/JJJJ-MM-DD-<sleutel>-onderwerp.md` | Een ticket of projecttaak uit het portaal, letterlijk (voorbeeld: `klanten/henz/2026-12-03-ser-864-flapping-issues.md`) |
| `klanten/acties-klanten.md` | De open acties bij klanten, op één lijst |
| `intern/<onderwerp>/` | Een intern onderwerp (`teamviewer`, `kluis`, `klantdocumentatie`, `werkwijze`, `beveiliging`, `opleiding`, `ideeen`), met de mail erover in `intern/<onderwerp>/mail/` |
| `intern/mail/` | Interne mail die bij geen onderwerp hoort |
| `intern/tools/<tool>/` | Alles over een tool of leverancier dat bij geen klant hoort: mail met support en training, documentatie, kennisdeling, met een overzicht `<tool>.md` (sinds 11 december 2026; eerste: `intern/tools/paxton/`). Het klantwerk zelf blijft bij de klant, met een link hierheen |
| `intern/overleg/` | Verslagen van overleggen; de mail met het verslag in `intern/overleg/mail/` |
| `development/<project>/` | Wat we bespreken over een eigen project in `~/Projects` (Neryx, portaal, huisstijl, docs, Milestone Toolkit, coding conventions, roadmap): vragen, ideeën, besluiten, taken en mail. Begin: `<project>.md`, bij Neryx `taken.md`; overzicht in `development/development.md`. De code en technische documentatie blijven in de repo, de analyse voor de roadmap en de WBSO in `~/Projects/roadmap` |
| `wbso/` | `aanvraag-2027/` (de aanvraag), `concepten/` (mails van Losseny), `mail/` (binnengekomen), `roadmap-wbso-2027/` |
| `intern/stage/<naam>/<naam>.md` | Per stagiair: werk dat hij kan oppakken en wat ermee is gedaan (sinds 9 december 2026; eerste: `intern/stage/jakub/jakub.md`). Geen beoordelingen of persoonlijke zaken (§6) |
| `planning/prioriteiten.md` | Alle taken op prioriteit, met wat er eerst nodig is (skill `prioriteiten`) |
| `planning/JJJJ/<maand>/planning-week-NN.md` | De weekplanning (skill `weekplanning`) |
| `planning/JJJJ/<maand>/uren/JJJJ-MM-DD.md` | Het urenlog van een dag: log, groepen, en wat er in het portaal staat (skill `uren-van-de-dag`) |
| `planning/mail-overzicht/mail-overzicht-JJJJ-MM-DD.md` | Overzicht van de mailbox op een datum (skill `mails-ophalen`) |

**Sjablonen:** een nieuw dossier, plan of nieuwe werkinstructie begint met een kopie uit `_sjablonen/`. Een plan heeft bovenaan
altijd een **Status**: voorstel, besloten, deels uitgevoerd, uitgevoerd, of vervangen (met een link naar het plan dat geldt).

**Zoeken op ticket:** [INDEX-tickets.md](INDEX-tickets.md), opnieuw te maken met `python3 -I scripts/ticket-index.py`.

**Eén onderwerp per bestand.** Gaat een bestand over meer dan één onderwerp, of staat er een plan in dat een ouder plan
vervangt, splits het dan (skill `dossier-opruimen`). Splitsen is verplaatsen: de tekst en de §-nummers blijven gelijk.

**Geen megabestanden** (besluit Losseny, 20 december 2026: *"mega bestanden zijn niet de bedoeling alles zo veel mogelijk verdeeld,
zodat het makkelijk te zien welke bestand welk onderwerp bespreekt en alles moet goed georganiseerd zijn in folders en die folders
moeten goed georganiseerd worden. Dit moet sowieso een standaard regel zijn in dzt personal"*):

- Verdeel zo veel mogelijk: liever een map met een bestand per onderwerp dan één lang bestand. De naam van een bestand zegt waar het
  over gaat.
- Organiseer de bestanden in mappen en de mappen zelf ook: bij veel bestanden van dezelfde soort een submap per soort of groep.
- Elke map heeft één hoofdbestand met de naam van de map, met de stand en een lijst van wat er in de map staat.
- Dit geldt ook voor wat een script of een agent schrijft. Voorbeeld: `development/dzt-portal-v2/v1/modules/` (een map per domein,
  daarin een map per module, daarin een bestand per functionaliteit).

Een nieuwe klant krijgt een map met een korte naam in kleine letters (`my-sherpa`, `tata-steel`). Is het onduidelijk waar
iets hoort: vraag het, en zet het niet in de hoofdmap.

## 3. De herkomstregel (altijd)

Bij elk punt: **waar het vandaan komt** (bestand, mail met thread-id, ticket met sleutel), **wie** het zei, vroeg of
besloot, en **wanneer** (absolute datum). Houd de soorten uit elkaar en schrijf erbij welke het is:

- **Gezegd** (wie, waar) · **Gevraagd** (wie aan wie) · **Besluit** (wie, datum) · **Voorstel** (wie, datum), nog niet
  besloten · **Gevonden** (Claude, datum).
- **Een voorstel van Claude is nooit een besluit.** Pas als Losseny (of Dennie) het besluit, wordt het "besluit Losseny,
  datum".
- Wat Losseny in een sessie zegt, leg je vast als "gezegd door Losseny, datum", letterlijk waar het kan.

## 4. Schrijfregels

- Nederlands, kort en feitelijk; absolute datums ("9 december 2026"), nooit "vandaag" of "morgen".
- **Geen emoji's.** Zekerheid met tekst: `[gecontroleerd]`, `[onbekend]`, *waarschijnlijk*. Status met woorden: "open",
  "niet gestart", "klaar".
- **Niets weggooien.** Fout of vervallen: ~~doorstrepen~~ met datum, wie en waarom.
- Een dossier heeft bovenaan "Stand" en "Waarom dit bestand bestaat", en onderaan (of in `logboek.md`) een **Logboek**.
  Verandert de stand, werk dan ook de regel "Stand" bovenaan bij, niet alleen het logboek.
- Eén feit op één plek; verwijs met een relatieve link in plaats van te kopiëren.
- Technische stappen uit algemene kennis (niet nagegaan voor deze klant) markeren als "algemene kennis, niet
  gecontroleerd". Kennisartikelen uit het portaal met de status "Ongetest" altijd zo noemen.

## 5. Bronnen letterlijk

Een mail, ticket of bericht gaat **ongewijzigd** in een bestand, met bovenaan: wat het is, van / aan / cc, datum en tijd
(Nederlandse tijd), waar het origineel staat (Gmail-onderwerp en thread-id, ticketsleutel, kanaal), bijlagen, wie het
ophaalde of aanleverde, en waarom het hier staat. Daarna de tekst letterlijk. Ontbreekt iets: `[onbekend]`. Werkwijze:
skill `verwerk-klantbron`.

## 6. Geheimen en privacy

- **Nooit** wachtwoorden, TeamViewer-ID's en -wachtwoorden, tokens, sleutels of persoonlijke links (agendalinks met token)
  in een bestand. Schrijf alleen *waar* het staat ("in de kluis, map Sherpa"). Staat er een in een bron: vervangen door
  `[geheim weggelaten]` en dat in de kop vermelden.
- Welke kluis: **[onbekend]** op 6 december 2026. Dennie noemt 1Password (vault van DZT, ingericht door Jona); Jona stelde
  Bitwarden self-hosted voor; oudere notities zeggen Bitwarden. Tot dat besloten is: "de kluis" schrijven.
- Contactgegevens van klanten (naam, telefoon) mogen in letterlijke bronnen; niet herhalen in dossiers of planningen.
- Persoonlijke zaken over collega's (bijvoorbeeld een beoordeling van een stagiair) niet verder verspreiden dan de bron.

## 7. Waar je informatie vindt

| Wat | Waar |
|---|---|
| Tickets en projecttaken van Losseny | DZT-portaal (connector DZT): `mijn_werk`, `werk_lezen`, `project_taken` |
| Storingen en procedures | DZT-kennisbank: `kennis_zoeken` |
| Mail en toezeggingen | Gmail: inbox én `in:sent` (wat Losseny zelf beloofde) |
| Neryx, WBSO, roadmap | `~/Projects/roadmap` (alleen lezen vanuit hier) |

Teams-meetings zijn niet leesbaar met deze sessie (de Meetings-koppeling mist de rechten); vraag Losseny om het verslag.

**Spreken bronnen elkaar tegen** (*voorstel* Claude, 16 december 2026), dan gaat dit voor:

1. Wat Losseny in deze sessie zegt.
2. Het portaal, voor de stand, de eigenaar en de deadline van een ticket; de uitgevoerde controle of nameting, voor hoe een
   systeem er nu bij staat.
3. De letterlijke bron (mail, ticket, WhatsApp); de nieuwste gaat voor.
4. Het logboek van het dossier.
5. De samenvatting in het dossier en de planning.

Meld de tegenspraak altijd en verbeter de lagere bron.

## 8. Vaste gegevens

- **Het team en wie wat oppakt** (gezegd door Losseny, 8 december 2026). Gebruik dit bij het verdelen van werk:

  | Wie | Rol | Taken toewijzen? |
  |---|---|---|
  | **Dennie Zaad** | Directeur; opdrachtgever van het meeste werk | Nee; alleen voor keuzes en besluiten |
  | **Edwin Nieuwenhuyse** | Projectmanager | **Nee, pakt geen taken op**; wel vragen over zijn projecten |
  | **Mahir Ezmar** | Interne en externe support, allround | Ja |
  | **Jona van der Kroon** | Stagiair; support en junior developer | Ja |
  | **Jakub Wieczorek** | Stagiair, allround | Ja |
- **Monk-modus:** twee blokken van minstens 4 uur per week voor Neryx (Dennie, mail "Monk modus en Planning",
  5 december 2026).
- **Schepen in de VS:** aan de oostkust is het 6 uur vroeger; contact met de boot vanaf ongeveer 15:00 Nederlandse tijd.

## 9. Git

- Lokale repo, geen remote. Commit na een afgeronde wijziging, met een korte Nederlandse boodschap.
- Vóór elke commit: de controles van §10, en `git diff --cached` nalopen op geheimen (§6).
- `.idea/` en `.DS_Store` staan in `.gitignore`.

## 10. Controles na elke wijziging

Vanuit de hoofdmap van dzt-personal:

```bash
# links (relatieve links naar .md-bestanden)
git ls-files -co --exclude-standard '*.md' | while read f; do d=$(dirname "$f"); grep -o '](\([^)#]*\.md\)' "$f" | sed 's/](//' | while read l; do case "$l" in http*) continue;; /*) t="$l";; *) t="$d/$l";; esac; [ -f "$t" ] || echo "KAPOT: $f -> $l"; done; done; echo links-ok

# emoji's
python3 -I -c "
import re,glob
p=re.compile('[%s-%s%s-%s%s%s]' % tuple(chr(c) for c in (0x1F300,0x1FAFF,0x2600,0x27BF,0x2B1B,0x2B1C)))
n={f:len(p.findall(open(f,encoding='utf-8').read())) for f in glob.glob('**/*.md',recursive=True)}
print('emoji:', {f:c for f,c in n.items() if c})"
```

Uitzondering: letterlijke bronnen (`*/mail/`, `*/bronnen/`, ticketkopieën) worden niet aangepast; tekens daarin tellen
niet mee. Op 6 december 2026 gold dat voor `klanten/my-sherpa/bronnen/2026-12-03-ticket-sherpa-opdracht.md` (lege vakjes) en
`klanten/port-of-rotterdam/mail/2026-12-04-incident-inc0225752-laptops-verdwenen.md`.

## 11. Skills

| Skill | Gebruik |
|---|---|
| `weekplanning` | "Maak de planning voor komende week", "zet de weekplanning op"; ook de **dagafsluiting** per dag (wat gedaan, deels, niet gedaan en waarom) |
| `verwerk-klantbron` | Er komt een mail, ticket of bericht over een klant of klus binnen: "verwerk dit", "ik kreeg dit van Dennie", een ticketsleutel |
| `mails-ophalen` | "Haal mijn mails binnen": elke mail vastleggen op de juiste plek, en per mail een reactie, een taak of geen actie |
| `mails-bespreken` | "Laten we een voor een langs de mails gaan": per mail de inhoud vertellen, feiten nakijken, per punt bespreken, concept, pas versturen na "ja verstuur", vastleggen |
| `wat-staat-open` | "Wat heb ik nog open", "welke taken hadden we voor Jakub": alleen lezen, uit het portaal, de planning, de dossiers en de mail |
| `prioriteiten` | "Zet mijn taken op prio", "waar kan ik nu aan beginnen": alle taken op volgorde in `planning/prioriteiten.md`, Neryx eerst, met per taak wat er eerst nodig is |
| `klus-op-afstand` | Een klus bij een klant plannen, stap voor stap uitvoeren, nameten en afronden (update, installatie, verhuizing) |
| `dossier-opruimen` | Een bestand is te lang, gaat over meerdere onderwerpen, of er moet iets verplaatst of hernoemd worden |
| `uren-van-de-dag` | "Log vandaag", "log: gebeld met Dennie", "maak mijn uren": Claude houdt per dag een log bij, groepeert wat bij elkaar hoort en zet het na akkoord in het portaal |
| `schrijf-mail` | Een mail, antwoord of WhatsApp-bericht namens Losseny opstellen of verbeteren, in zijn eigen stijl (niet AI-achtig); met voorbeelden van zijn eigen mails |
| `code-ontleden` | "Ontleed de code van <project>", "breng alle functionaliteiten in kaart": een codebase per module en per functionaliteit beschrijven met vindplaatsen, zonder oordeel; voorbeeld `development/dzt-portal-v2/v1/` |
| `onderzoeken` | "Laten we dit eerst onderzoeken", "zoek uit wat nog onbekend is", "zijn er alternatieven": een keuze uitzoeken voordat er besloten wordt, van probleem en genummerde punten via bronnen en bespreking per punt naar een proef of besluit; voorbeeld `intern/kluis/` |
| `plan-van-aanpak` | "Tijd voor een plan van aanpak", "maak een roadmap voor <project>": samen met Losseny van doel en eisen via overgang, afbakening en techniek naar milestones en features; na het ontleden met `code-ontleden`; voorbeeld `development/dzt-portal-v2/roadmap/` |

## Logboek

- **6 december 2026** (Losseny vroeg, Claude schreef): eerste versie, met `git init` en de skills `weekplanning` en
  `verwerk-klantbron`.
- **8 december 2026** (Losseny vroeg om een skill voor uren, met de transcripties van de chats als bron; Claude schreef): skill `uren-van-de-dag` met het script `dag-uit-transcripties.py`.
- **8 december 2026** (besluit Losseny): dagafsluiting per dag in de weekplanning; skills `weekplanning` en `uren-van-de-dag` aangepast.
- **8 december 2026** (gezegd door Losseny): rollen van het team in §8, met wie taken oppakt.
- **9 december 2026** (Losseny vroeg om een map `stage` met een map `jakub`; Claude schreef): `stage/<naam>/` toegevoegd aan de indeling in §2.
- **11 december 2026** (besluit Losseny: *"maak in intern een folder genaamd tools en dan paxton. en dan alles gerelateerd aan paxton zet je daar"*; Claude schreef): `intern/tools/<tool>/` toegevoegd aan de indeling in §2.
- **11 december 2026** (gezegd door Losseny: *"ik begeleid zijn stage"*): Losseny begeleidt de stage van Jona; map `stage/jona/` met de BPV-opdrachten.
- **12 december 2026** (Losseny vroeg: *"eerst de skill en dan kunnen we het gelijk testen en verbeteren waar nodig"*; Claude schreef): skill `schrijf-mail` met voorbeelden van eigen mails van Losseny.
- **16 december 2026** (Losseny vroeg om meer structuur: *"beter orgenaisern onder folders en sub folders en dingen beter groeperen"*; Claude deed het): `klanten/`, `intern/<onderwerp>/` en `INDEX.md` in §2, de regel "één onderwerp per bestand", en de skills `mails-ophalen`, `wat-staat-open`, `klus-op-afstand` en `dossier-opruimen`.
- **16 december 2026** (Losseny gaf de opbouw van de Logidon-documentatie opnieuw als inspiratie: *"je kan hier ook wat inspiratie uit halen"*, [bron](intern/klantdocumentatie/bronnen/2026-12-12-logidon-odoo-documentatie-structuur.md); Claude schreef): `_sjablonen/`, de status bovenaan een plan, de rangorde van bronnen in §7 en `INDEX-tickets.md`. Niet overgenomen: genummerde hoofdmappen, een README per map en dagelijkse statusbestanden.
- **16 december 2026** (Losseny: *"moet dat niet naar intern dan??"*; Claude deed het): `overleg/` verplaatst naar `intern/overleg/`. Een overleg over één klant komt bij die klant in `bronnen/` (voorstel Claude).
- **16 december 2026** (Losseny: *"alles wat we bespreken dat over die projecten gaan dan in development map"*; Claude schreef): `neryx/` naar `development/neryx/`, een map per project in `development/`; ook `stage/` naar `intern/stage/` (*"stage mag ook naar intern"*).
- **17 december 2026** (besluit Losseny: *"jij logt"*; Claude schreef): urenlog per dag in `planning/JJJJ/<maand>/uren/`, skill `uren-van-de-dag` uitgebreid.
- **17 december 2026** (Losseny: *"laten we dit in prios opzetten en dan een skill voor maken"*; Claude schreef): `planning/prioriteiten.md` en de skill `prioriteiten`.
- **20 december 2026** (besluit Losseny: *"Dit moet sowieso een standaard regel zijn in dzt personal"*; Claude schreef): de regel "Geen megabestanden" in §2; `development/dzt-portal-v2/` voor het ontleden van v1 van het portaal.
- **21 december 2026** (besluit Losseny: *"eerst wil ik een skill hebben deze ontledening proces dat we hebben gedaan"*; Claude schreef): skill `code-ontleden`; in `development/dzt-portal-v2/` de mappen `v1/` (de ontleding) en `roadmap/` (het plan van aanpak voor v2).
- **21 december 2026** (besluit Losseny: *"de manier hoe we de pva/roadmap maken wordt een skill zodat we hetzelfde kunne doen voor neryx"*; Claude schreef): skill `plan-van-aanpak`.
- **23 december 2026** (Losseny: *"Had je al een skill gemaakt van de manier hoe we de mails bespreken??"*; Claude schreef): skill `mails-bespreken`.
- **23 december 2026** (Losseny: *"ik wil de manier hoe we hebben onderzocht als skill vastleggen"*; Claude schreef): skill `onderzoeken`, op basis van het onderzoek naar de kluis.
