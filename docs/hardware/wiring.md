# Bedrading op basis van de foto's

Zie het [fotografisch aansluitschema](aansluitdiagram.svg). De lijnen zijn functielabels. De gebruiker meldt een radarkabel met geel = GND, wit = TX, rood = RX en zwart = 5V; controleer deze mapping v??r aansluiten door meting. De lijnkleuren in het schema zijn niet de kabelkleuren. Meet alle aders met een multimeter door en label ze. De afbeelding toont aansluitingen bij tekstlabels, niet letterlijk de route van een draad op het breadboard.

| Verbinding | Draadlabel | Status |
|---|---|---|
| Pc USB ? T-HMI USB-C | USB | Data-USB-kabel |
| Tweede 5 V USB-bron ? voeding USB-C | USB | Geen DC-bus gebruiken |
| Voeding 5V-kant ? radar 5V | rood | Na model-, rail- en spanningscontrole |
| Voeding GND ? radar GND | zwart | Dezelfde rail |
| Middelste Grove GND ? dezelfde GND-rail | zwart | Na doormeten adapter |
| Radar TX ? middelste Grove IO18 (UART RX) | geel | Na controleren van de ader en GPIO |
| Radar RX ? middelste Grove IO17 (UART TX) | groen | Na controleren van de ader en GPIO |
| Middelste Grove VDD3 | geen | Los en ge?soleerd laten |

Gebruik voor radar 5V en GND de JST-kabel en male-male jumpers naar de rails; steek elke jumper in het bijbehorende female uiteinde. Voor TX en RX: gebruik ieder een afzonderlijke breadboardrij, met een jumper van de female radarader en een jumper van de betreffende Grove-ader. Controleer continu?teit en onderlinge isolatie van de rijen. Een vrouwelijke Grove-uitgang en vrouwelijke radaruitgang mogen ook gekoppeld worden met ge?soleerde male-male-koppelcontacten. Sluit geen 5 V op VDD3 of een GPIO aan. Verbind de voedingen uitsluitend via GND.
