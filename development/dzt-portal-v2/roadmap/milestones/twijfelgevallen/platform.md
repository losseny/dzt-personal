# Twijfelgevallen: platform

**Hoort bij:** [twijfelgevallen.md](twijfelgevallen.md). Meldingen van de schrijver van dit domein, letterlijk uit zijn verslag (21 december 2026).

1. ACH-09, ACH-10 en ACH-13 (het AI-model meten en het scherm AI en automatisering) staan samen in een eigen feature en niet bij de achtergrondtaken; UIT-37 (AI-meting uit het serverlog) staat bij uitrol-en-bewaking in Hulpmiddelen voor ontwikkelaars, omdat features per module blijven.
2. SRV-30 (de urenroutes), SRV-31 (de audit van één object) en SRV-34 (de CEO-route van Learning) staan in Gedeelde routes van het portaal, hoewel hun gedrag bij uren en learning hoort.
3. UIT-33 en UIT-34 (de voordeur) vormen samen een kleine feature met twee functionaliteiten; SRV-03 (de tweede luisteraar voor de voordeur) staat bij server in De server starten en afsluiten.
4. GEH-05 tot en met GEH-10 (de koppeling met Notion) zijn een eigen feature met als open vraag of die meegaat als Notion wordt opgezegd.
5. SAM-05 tot en met SAM-11 (de publicatie van Codex) en SAM-01 tot en met SAM-04 en SAM-18 tot en met SAM-21 (werkregels en documentatie) staan elk in een eigen feature. Volgens de afbakening is het eerste open en is het tweede geen functionaliteit; ze zijn geplaatst om de telling sluitend te houden.
6. IDT-10 tot en met IDT-12 (van identiteit naar account, Geen toegang) zijn een aparte kleine feature naast Inloggen en uitloggen.

## Opmerkingen van de schrijver

Er staan 45 featurebestanden in de 9 mappen uit de werklijst. Per module is het aantal geplaatste functionaliteiten gelijk aan het aantal in de ontleding; er is geen code dubbel en alle titels komen letterlijk uit de koppen van de functionaliteitbestanden. UIT-38 is een verwijzing na een verplaatsing en telt dus niet mee. In de geschreven bestanden staat nergens ', en' en alle relatieve links in alle bestanden wijzen naar een bestaand bestand. scripts/milestones.py heb ik niet gedraaid omdat het de hoofdbestanden schrijft; de controle is gedaan met een eigen leesscript.
