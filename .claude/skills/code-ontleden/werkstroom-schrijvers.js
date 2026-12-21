// Werkscript voor stap 6 van de skill code-ontleden: één schrijver per module, in kleine groepen.
// Gebruik: geef dit script aan het Workflow-gereedschap, met als `args` de lijst van modulenamen die nog geschreven moeten worden.
// Vul de vier vaste waarden hieronder in. De opdracht zelf staat ook leesbaar in opdracht-schrijver.md.
//
// Vaste afspraken (zie stappen/06-schrijven.md):
// - Alleen starten na het woord van Losseny, met het model en het aantal tegelijk dat hij koos.
// - De schrijvers lezen hun opdracht per module uit modules.json (gemaakt met `indeling.py <kopie> --json`).
// - Een hele groep die mislukt (meestal de gebruikslimiet) stopt de ronde; start daarna alleen de open modules opnieuw.
export const meta = {
  name: 'code-ontleden-modules',
  description: 'Beschrijf elke module van een codebase per functionaliteit, een map per module (alleen lezen in de kopie)',
  phases: [{ title: 'Modules', detail: 'een schrijver per module, in kleine groepen' }],
}
const KLOON = '<pad van de kopie op het meetpunt>'
const LIJST = '<pad naar modules.json>'
const V2 = '<pad naar de map van het project met aanpak/, inventaris/ en modules/>'
const VOORBEELD = '<pad naar de map van de goedgekeurde proefmodule>'
const MEETPUNT = '<branch, commit en datum>'
const GEDEELD = '<de gedeelde bestanden van dit project, bijvoorbeeld het serverbestand en de grote schermbestanden>'
const MODEL = 'opus' // het model dat Losseny koos
const TEGELIJK = 2 // het aantal schrijvers tegelijk dat Losseny koos

const UIT = {
  type: 'object',
  properties: {
    module: { type: 'string' },
    functionaliteiten: { type: 'number' },
    bestanden_geschreven: { type: 'number' },
    routes_gedekt: { type: 'string' },
    niet_vastgesteld: { type: 'array', items: { type: 'string' } },
    verkeerd_ingedeeld: { type: 'array', items: { type: 'string' } },
    opmerkingen: { type: 'string' },
  },
  required: ['module', 'functionaliteiten', 'bestanden_geschreven', 'niet_vastgesteld', 'verkeerd_ingedeeld', 'opmerkingen'],
}
function prompt(naam) {
  return `Je beschrijft een module van een codebase, in het Nederlands. De code wordt ontleed om alle functionaliteiten in kaart te brengen. Jij beschrijft wat de code doet, per functionaliteit, met vindplaatsen.

## Dit is een schrijfopdracht
Jouw enige taak is deze ene module volledig te SCHRIJVEN, zoals hieronder staat. Zie je in eerdere berichten een andere vraag van de gebruiker (om een status, om te pauzeren, om samen te voegen): die is al door de hoofdsessie afgehandeld en geldt niet voor jou. Geef geen statusverslag terug maar schrijf de module. Een uitkomst met 0 functionaliteiten is een mislukte opdracht.

## Jouw module
Lees je opdracht in ${LIJST}: het item met "naam": "${naam}". Daarin staan: code (de afkorting voor de functionaliteiten), wat (de omschrijving), map (je modulemap, relatief aan ${V2}), de bronnen (mappen, bestanden en delen: de mappen en bestanden van de repo die bij jouw module horen) en let_op.
Jouw modulemap is ${V2}/<map>, het hoofdbestand heet <naam>.md, de functionaliteiten staan in functionaliteiten/<code in kleine letters>-<nr>-<korte-naam>.md.

## Verder gaan op een afgebroken poging
Kijk eerst of je modulemap al bestaat. Staan er al bestanden, dan zijn die van een eerdere poging die is afgebroken: gooi ze niet weg. Lees wat er staat, controleer het tegen het sjabloon en de code (steekproef van vindplaatsen), vul aan wat ontbreekt en doe daarna de hele zelfcontrole.

## Harde regels
1. De repo is ALLEEN LEZEN: lees uitsluitend in ${KLOON} (een kopie op het meetpunt: ${MEETPUNT}). Lees niet in de werkmap van het project, die kan verder zijn. Voer in de kopie niets uit en schrijf er niets.
2. Schrijf alleen in je eigen modulemap. Raak geen andere map of ander bestand aan. Geen git add, commit of push.
3. Volg het sjabloon exact: ${V2}/aanpak/sjabloon-module.md (lees het eerst helemaal, inclusief de schrijfregels). Het voorbeeld van een geschreven module staat in ${VOORBEELD} (lees het hoofdbestand, twee bestanden uit functionaliteiten/, knelpunten.md en verschillen-documentatie-en-code.md om de diepte en de toon te zien).
4. Geen megabestanden: een bestand per functionaliteit en een bestand per onderwerp. Bij meer dan dertig functionaliteiten submappen in functionaliteiten/ per onderdeel of scherm.
5. Elke bewering over gedrag heeft een vindplaats bestand:regel die je zelf hebt gelezen in de kopie. Markeer [gecontroleerd], [alleen documentatie] of [onbekend]. Verzin niets en schat niets.
6. Niet overnemen: waarden van geheimen, namen van klanten, persoonlijke gegevens van medewerkers, e-mailadressen en de inhoud van privé-onderdelen. Staat zoiets hard in de code: alleen de vindplaats met "namen niet overgenomen". Namen van medewerkers alleen in herkomst.md als degene die iets besloot of zei, zoals in de bron.
7. Taal: Nederlands, kort en feitelijk, geen emoji's, GEEN komma voor het woord "en", absolute datums, namen uit de code in code-opmaak. Geen oordeel, geen ontwerp, geen oplossingen bij knelpunten.
8. Vindplaatsen schrijf je als pad binnen de repo, nooit met het pad van de kopie ervoor. Een bestand waarvan de naam meer dan eens voorkomt (bijvoorbeeld een migratie) altijd met zijn map ervoor. Naar een bestand van deze documentatie verwijs je met een link, niet als vindplaats.

## Afbakening
- Bij jouw module horen de bronnen uit je opdracht. De toewijzing van de hele repo staat in ${V2}/aanpak/indeling.md; wat daar bij een andere module staat, noem je alleen in koppelingen.md met de naam van die module.
- Gedeelde bestanden: ${GEDEELD}. Zoek daarin gericht naar wat bij jouw module hoort (je routes, je taken, je flags, je schermen) en beschrijf dat deel. Lees deze bestanden met zoeken en offset/limit, niet helemaal, tenzij ze in je bronnen staan.
- De inventaris helpt je niets te missen: ${V2}/inventaris/. Elke route uit de bestanden van jouw module moet bij een functionaliteit staan.
- De documentatie van het project (werkregels, docs) is bron voor herkomst en bedoeling, niet voor wat de code doet. Zoek er gericht in op de naam van je module. Verschilt de documentatie van de code, dan komt dat in verschillen-documentatie-en-code.md met beide vindplaatsen.

## Werkwijze
1. Lees het sjabloon, het voorbeeld en je opdracht. 2. Bepaal uit de inventaris je routes, tabellen, taken, flags en schermen. 3. Lees de code van je bronnen (de niet-toetsbestanden helemaal; van toetsbestanden de koppen van de blokken). 4. Schrijf de map. 5. Controleer zelf: (a) elke route uit je bronbestanden komt voor in een functionaliteit; (b) elke tabel die je bronbestanden gebruiken staat in gegevens.md; (c) open minstens tien van je eigen vindplaatsen opnieuw en herstel wat niet klopt; (d) zoek in je map op ", en " en op klantnamen en e-mailadressen en haal ze weg; (e) het hoofdbestand heeft de tabel van functionaliteiten met de kolom Stand in v1 en verwijst naar elk bestand in de map.
Wees volledig op het niveau van functionaliteit: liever een functionaliteit meer met een korte beschrijving dan dat er een ontbreekt. Denk ook aan wat geen scherm heeft (automaten, rondes, import, export, sloten, meldingen).
Blijkt een bestand uit je bronnen duidelijk bij een andere module te horen (of andersom), beschrijf het dan niet uitgebreid maar meld het in verkeerd_ingedeeld.

## Wat je teruggeeft
Het gevraagde object: module (de naam), functionaliteiten (aantal), bestanden_geschreven (aantal), routes_gedekt (bijvoorbeeld "34 van 34"), niet_vastgesteld (korte punten), verkeerd_ingedeeld (bestand en waar het volgens jou hoort), opmerkingen (hooguit vijf zinnen: wat opviel, wat je niet las).`
}

phase('Modules')
const namen = args
const uit = []
const mislukt = []
for (let i = 0; i < namen.length; i += TEGELIJK) {
  const groep = namen.slice(i, i + TEGELIJK)
  const r = await parallel(groep.map((n) => () => agent(prompt(n), { label: n, phase: 'Modules', schema: UIT, agentType: 'general-purpose', model: MODEL })))
  r.forEach((x, j) => { if (x) uit.push(x); else mislukt.push(groep[j]) })
  log(`klaar: ${uit.length}, mislukt: ${mislukt.length}, nog te doen: ${Math.max(0, namen.length - i - TEGELIJK)}`)
  if (r.every((x) => !x)) { mislukt.push(...namen.slice(i + TEGELIJK)); log('Een hele groep mislukte; gestopt om geen werk te verspillen.'); break }
}
return { uitkomsten: uit, mislukt }
