# Stap 2: het meetpunt vastzetten

Stap van de skill [code-ontleden](../SKILL.md). Vorige: [01-voorbereiden.md](01-voorbereiden.md). Volgende: [03-inventaris.md](03-inventaris.md).

**Wat je doet:** één commit kiezen en daar een eigen kopie van maken. **Wat je bereikt:** elke bewering is na te rekenen op
dezelfde code, ook als de werkmap doorgaat.

## Waarom een eigen kopie

Bij het portaal stond de werkmap een paar uur na de start al tien commits verder. Het inventarisscript weigerde toen terecht. Lees
daarom nooit in de werkmap van het project en raak die niet aan (geen `checkout`, geen `stash`).

## Zo doe je het

```bash
git -C <werkmap van het project> rev-parse HEAD            # de commit
git -C <werkmap van het project> log -1 --format='%ad' --date=iso
git clone --no-checkout <werkmap van het project> <pad van de kopie>
git -C <pad van de kopie> checkout --detach <volledige commit>
git -C <pad van de kopie> status --short | wc -l            # moet 0 zijn
```

- Zet de kopie buiten de repo van de code en buiten dzt-personal. In een achtergrondsessie: de tijdelijke map van de sessie; die
  verdwijnt met de sessie, dus schrijf in `aanpak/aanpak.md` hoe de kopie opnieuw te maken is.
- Vul `scripts/project.json` in: naam, branch, de volledige commit en de datum voluit.
- Noem het meetpunt in het hoofdbestand en bovenaan elk document: `<project>`, branch, de eerste acht tekens van de commit, datum.

## Bij meer repo's

Een kopie en een `project.json` per repo, of één map per repo onder de documentatie. Leg in het hoofdbestand per repo het meetpunt
vast.

## Klaar als

De kopie op de commit staat zonder wijzigingen en het hoofdbestand en `project.json` het meetpunt noemen.
