# Hoe de software werkt

De radar meet waar mensen of andere doelen zich bevinden. De LilyGO ontvangt die metingen, rekent uit waar de stippen op het scherm horen en tekent ze. De blauwe boog is een animatie; die doet zelf geen metingen.

```text
LD2450-radar → kabel met meetgegevens → LilyGO → stippen op het scherm
```

In **demomodus** levert een simulator verzonnen meetgegevens aan dezelfde software. Zo kun je de weergave zonder radar testen. Op het scherm staat dan `DEMO`. De demomodus staat standaard uit.

## Wat gebeurt er met een meting?

1. De radar stuurt korte berichten via de TX- en RX-draden. Deze manier van communiceren heet **UART**.
2. De parser, een stukje code dat berichten uitleest, controleert het begin, het einde en de lengte. Als een bericht in stukjes binnenkomt, wacht hij op de rest. Bij een beschadigd bericht zoekt hij het volgende begin.
3. Ieder bericht kan gegevens van maximaal drie doelen bevatten. De software leest hun positie en snelheid uit. Lege plekken worden niet als doel getoond.
4. De tracker maakt de beweging van elke stip iets rustiger. Verdwijnt een doel, dan blijft zijn laatste positie kort zichtbaar en vervaagt die.
5. De schermcode tekent de witte doelen en een blauwe boog die naar buiten beweegt. De s3lcd-driver stuurt de volledige schermbuffer naar het display. `PWR --` reserveert een plek voor een latere batterijmeting; er wordt nu geen laadniveau gemeten.

Als er geen bruikbare berichten binnenkomen, verschijnt `WAIT` en `NO DATA`. Een lege, geldige meting geeft `NO TARGETS`. De software schakelt niet zelf over op verzonnen doelen.

## Waar staan de onderdelen?

| Bestand of map | Functie |
|---|---|
| `src/main.py` | Start de onderdelen en herhaalt het lezen en tekenen. |
| `src/config.py` | Instellingen zoals demomodus, bereik en aansluitpinnen. |
| `src/radar/` | Leest en controleert radarberichten; bevat ook de simulator. |
| `src/app/tracker.py` | Houdt doelen tijdelijk bij en rekent posities om naar schermpunten. |
| `src/display/renderer.py` | Tekent het scherm met behulp van de s3lcd-driver. |
| `tests/` | Controles die je op een gewone computer kunt uitvoeren. |

## Goed om te weten

De radar rapporteert posities in millimeters, gemeten ten opzichte van zichzelf. Het scherm tekent alleen punten binnen het ingestelde bereik en de hoek van 60 graden links en rechts. Een doel kan dus wel in de gegevens staan maar buiten het getekende gebied vallen.

Elk bericht heeft drie plekken voor doelen. Die plekken zijn geen gegarandeerd blijvende namen: als de radar de volgorde verandert, kan een stip verspringen. De weergegeven afstand gebruikt alleen de nieuwste metingen; een vervaagde stip is een oudere meting.

Volgens de [Hi-Link-handleiding V1.00](https://catalog.tinytronics.nl/product_files/006000_HLK-LD2450-Instruction-Manual.pdf) is een radarbericht 30 bytes lang. De parser controleert de structuur, maar deze berichten hebben geen checksum: sommige beschadigingen kunnen daardoor onopgemerkt blijven. De gebruikte tekencodes voor positieve en negatieve waarden volgen die handleiding. De toepassing stuurt momenteel geen radarcommando's.

De schermdriver en deze weergave zijn **nog niet op jouw bord getest**. Ook het aanraakscherm wordt nog niet gebruikt. Zie [installatie](installation.md) en [testen](testing.md) voor wat nog gecontroleerd moet worden.
