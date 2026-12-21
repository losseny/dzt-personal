// Werkscript voor stap 8 van de skill plan-van-aanpak: een schrijver per domein, in kleine groepen.
// Gebruik: geef dit script aan het Workflow-gereedschap, met als `args` de lijst van domeinen die nog geschreven moeten worden.
// Vul de vaste waarden hieronder in. De opdracht staat ook leesbaar in opdracht-feature-schrijver.md.
//
// Vaste afspraken (zie stappen/08-milestones-en-features.md):
// - Alleen starten na het woord van Losseny, met het model en het aantal tegelijk dat hij koos.
// - De werklijst per domein komt uit `milestones.py --json`.
// - Een hele groep die mislukt stopt de ronde; start daarna alleen de open domeinen opnieuw.
export const meta = {
  name: 'plan-van-aanpak-features',
  description: 'Verdeel de functionaliteiten van de oude versie per domein over features onder de milestones van de roadmap',
  phases: [{ title: 'Features', detail: 'een schrijver per domein, in kleine groepen' }],
}
const V2 = '<pad naar de map van het project met v1/ en roadmap/>'
const LIJST = '<pad naar de werklijst uit milestones.py --json>'
const PROJECT = '<naam van het project>'
const BESLUITEN = '<de bestanden met eisen en besluiten waar een feature naar kan verwijzen, bijvoorbeeld roadmap/eisen.md>'
const MODEL = 'opus' // het model dat Losseny koos
const TEGELIJK = 2 // het aantal schrijvers tegelijk dat Losseny koos

const UIT = {
  type: 'object',
  properties: {
    domein: { type: 'string' },
    modules: { type: 'array', items: { type: 'object', properties: {
      module: { type: 'string' }, features: { type: 'number' }, functionaliteiten_geplaatst: { type: 'number' }, functionaliteiten_in_v1: { type: 'number' } },
      required: ['module', 'features', 'functionaliteiten_geplaatst', 'functionaliteiten_in_v1'] } },
    twijfelgevallen: { type: 'array', items: { type: 'string' } },
    opmerkingen: { type: 'string' },
  },
  required: ['domein', 'modules', 'twijfelgevallen', 'opmerkingen'],
}
function prompt(domein) {
  return `Je schrijft features voor de roadmap van de nieuwe versie van ${PROJECT}, in het Nederlands. De oude versie is helemaal ontleed in functionaliteiten. Elke functionaliteit die meegaat moet bij precies een feature komen te staan. Jij doet dat voor een domein.

## Dit is een schrijfopdracht
Jouw enige taak is de features van dit ene domein volledig te SCHRIJVEN. Zie je in eerdere berichten een andere vraag van de gebruiker (om een status, om te pauzeren, om samen te voegen): die is al door de hoofdsessie afgehandeld en geldt niet voor jou. Geef geen statusverslag terug maar schrijf. Een uitkomst met 0 features is een mislukte opdracht.

## Jouw domein
Domein: ${domein}. Lees je werklijst in ${LIJST}: de sleutel "${domein}" geeft per module van dat domein: module, code, milestone, map (de map waar je de features van die module schrijft, relatief aan ${V2}/roadmap), het aantal functionaliteiten en de groepen waarin de ontleding ze heeft gezet.

## Wat je leest (alleen lezen; lees GEEN code)
- Het sjabloon, eerst en helemaal: ${V2}/roadmap/milestones/sjabloon-feature.md
- De milestones: ${V2}/roadmap/milestones/milestones.md
- Per module de ontleding: ${V2}/v1/modules/${domein}/<module>/<module>.md (de tabel Functionaliteiten met code, titel en stand), knelpunten.md en koppelingen.md in dezelfde map. De lijst van alle functionaliteiten van het domein staat ook in ${V2}/v1/index/${domein}.md. Open een bestand van een functionaliteit alleen als de titel niet genoeg zegt om hem in te delen.
- De afbakening van je domein: ${V2}/roadmap/afbakening/${domein}.md
- De eisen en besluiten waar een feature naar kan verwijzen: ${BESLUITEN}

## Wat je schrijft
Per module: een bestand per feature in de map van die module (${V2}/roadmap/<map uit de werklijst>/<korte-naam>.md), exact volgens het sjabloon. De map bestaat mogelijk nog niet: maak hem aan. Schrijf NIET het hoofdbestand van de milestone en geen andere bestanden: die maakt een script.

Harde regels:
1. Elke functionaliteit van elke module in je werklijst staat bij precies een feature, onder "## Vervangt uit v1", exact als: - CODE-NN - titel (de code met twee cijfers zoals in de ontleding, de titel uit de ontleding). Functionaliteiten die in de ontleding alleen nog een verwijzing zijn na een verplaatsing (er staat "Verplaatst" en geen regel "Wat") tellen niet mee en neem je niet op.
2. Een feature is wat een gebruiker of beheerder als een ding herkent. Begin bij de groepen van de ontleding; splits een groep als er duidelijk verschillende dingen in zitten en voeg samen wat bij elkaar hoort. Richtlijn, geen eis: tussen de drie en de vijftien functionaliteiten per feature.
3. Geen oplossingen, geen ontwerp, geen schattingen (geen uren, dagen of data). Onder "Wat anders moet dan in v1" alleen wat de afbakening besloot en de knelpunten die de feature raken, als "knelpunt <nr>: <titel>" uit knelpunten.md van de module.
4. Niet overnemen: namen van klanten, persoonsgegevens, e-mailadressen, geheimen en de inhoud van prive-onderdelen (alleen wat het scherm kan en wie erbij mag).
5. Taal: Nederlands, kort en feitelijk, geen emoji's, GEEN komma voor het woord "en".
6. De links in het statusblok zijn relatief en moeten kloppen: vanuit een featurebestand is de milestone ../<milestone>.md, de module in de ontleding ../../../../v1/modules/${domein}/<module>/<module>.md en de afbakening ../../../afbakening/${domein}.md.
7. Schrijf alleen in de mappen uit je werklijst. Geen git add, commit of push.
8. Bij een module die volgens de afbakening wordt samengevoegd (geen eigen module meer) schrijf je de features wel in haar eigen map en zet je in "Wat anders moet dan in v1" waar ze bij gaat horen.

## Controle aan het eind
Tel per module: het aantal functionaliteiten in de tabel van de ontleding (zonder de verplaatste) en het aantal dat je onder "Vervangt uit v1" hebt geplaatst. Die moeten gelijk zijn en geen code mag twee keer voorkomen. Zoek in wat je schreef op ", en ". Controleer van drie featurebestanden of de links in het statusblok naar een bestaand bestand wijzen.

## Wat je teruggeeft
Het gevraagde object: domein; per module het aantal features, het aantal geplaatste functionaliteiten en het aantal in de ontleding; twijfelgevallen (functionaliteiten of features waarvan je twijfelde waar ze horen, kort); opmerkingen (hooguit vijf zinnen).`
}
phase('Features')
const domeinen = args
const uit = [], mislukt = []
for (let i = 0; i < domeinen.length; i += TEGELIJK) {
  const groep = domeinen.slice(i, i + TEGELIJK)
  const r = await parallel(groep.map((d) => () => agent(prompt(d), { label: d, phase: 'Features', schema: UIT, agentType: 'general-purpose', model: MODEL })))
  r.forEach((x, j) => { if (x) uit.push(x); else mislukt.push(groep[j]) })
  log(`klaar: ${uit.length}, mislukt: ${mislukt.length}, nog te doen: ${Math.max(0, domeinen.length - i - TEGELIJK)}`)
  if (r.every((x) => !x)) { mislukt.push(...domeinen.slice(i + TEGELIJK)); log('Een hele groep mislukte; gestopt.'); break }
}
return { uitkomsten: uit, mislukt }
