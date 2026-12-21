# Twijfelgevallen: uren-en-reizen

**Hoort bij:** [twijfelgevallen.md](twijfelgevallen.md). Meldingen van de schrijver van dit domein, letterlijk uit zijn verslag (21 december 2026).

1. URN-24, URN-34, URN-35, URN-36 (de reis bij een klantuur) staan als feature in m03-uren, terwijl Ritten en reiskosten in m08 zit en alles in v1 achter een flag staat die uit staat. Dit staat als open vraag in reis-bij-een-klantuur.md.
2. URN-16 (uren importeren uit CSV of Excel) en URN-13 (tarieven per uur) staan bij de feature Overzicht, tarieven, export en import van uren. Ze kunnen ook bij Uren schrijven of bij een eigen feature voor beheer horen.
3. URN-46 (de schakelaars van Uren zetten) staat samen met de herinnering en de meldingen per toestel. Het is eigenlijk beheer.
4. URN-41 en URN-42 (offline) vormen een feature met maar twee functionaliteiten. DEC-14 en DEC-15 (doorbelasten) en URN-12, URN-30, URN-32 en URN-33 (snel schrijven) zijn ook klein.
5. VRL-01 en VRL-16 (verlof aanzetten) staan samen met VRL-14 en VRL-15 (tonen in Mijn week en in Wie is waar).
6. DEC-08 (een concept uit een reis bevestigen) en DEC-09 (een bon bij opslaan aan Amex koppelen) staan bij Een bon inleveren. Ze passen ook bij de buitenlandreis of bij Amex koppelen van Ritten.
7. De groep team van uren-mcp (MCP-22 tot en met MCP-37) is gesplitst in tickets, projecten en inkoop (11) en projectdocumenten en documentatie (5). De groep zoeken-notities-portaal is gesplitst in zoeken en notities (MCP-55 tot en met MCP-59) en feedback, nieuws en meldingen (MCP-60 tot en met MCP-62).

## Opmerkingen van de schrijver

Ik heb 39 featurebestanden geschreven in m03-uren/uren, m06-home-en-koppeling/uren-mcp en m08-rond-uren/{declaraties,payroll,ritten-en-reiskosten,verlof}. Alle 199 functionaliteiten staan er precies één keer in, er is geen ', en' gevonden en de links in het statusblok van drie bestanden wijzen naar bestaande bestanden. De titels en de knelpunten zijn letterlijk uit de ontleding gehaald met een hulpscript: [pad weggelaten] Uren-mcp heeft volgens knelpunten.md 20 knelpunten, terwijl de afbakening er 19 noemt. Bij de verwijzingen naar milestones onder 'Hangt af van' heb ik zelf ingeschat bij welke milestone een module hoort (bijvoorbeeld Notities in 15, Wie is waar en de huisstijl zonder milestone), dus die zijn het nakijken waard.
