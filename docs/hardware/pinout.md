# Pinout: onderdelen op de foto's

![Achterkant T-HMI](../../data/pictures/lilygo.jpg)

De print draagt **T-HMI V1.2**. In de getoonde foto staat USB boven en de drie Grove-connectors rechts. Op de middelste connector staan van boven naar beneden: **IO18, IO17, VDD3, GND**. De bovenste heeft IO44/IO43 en de onderste IO16/IO15. Gebruik voor dit plan de middelste. VDD3 is de 3,3 V-rail en blijft los. De connectoropdruk bewijst de contactaanduiding, niet de kleuren van de aangesloten adapter; meet die per ader door.

Voorstel: IO18 = UART RX en IO17 = UART TX, in software instelbaar. In [LilyGO's T-HMI-voorbeeld](https://github.com/Xinyuan-LilyGO/T-HMI/blob/master/examples/power_on/pins.h) gebruiken display, touch, SD en voeding andere GPIO's; hierin is geen conflict met 17/18 te zien. Dit voorbeeld bewijst niet zelfstandig dat er op elke revisie geen andere verbindingen zijn. Gebruik de poort niet tegelijkertijd voor I?C of andere hardware.

![Radar achterzijde](../../data/pictures/20261204_190927.jpg)

De radarprint draagt V1.1. Op de foto staat de witte vierpolige connector rechts; van boven naar beneden staan **GND, TX, RX, 5V** bij de contacten. TX is de zender van de radar, RX de ontvanger. Volgens de gebruiker past een tweede kabel in de witte connector; vanaf GND zijn de kleuren geel, wit, rood, zwart. Dit geeft **geel = GND, wit = TX, rood = RX, zwart = 5V** als voorlopige mapping. Controleer iedere ader met de SP45 op continu?teit: de kleurvolgorde is nog niet doorgemeten. Laat PA9 en 3.3V op de andere connector los.

De [productpagina van Hi-Link](https://hlktech.com/Goods-352.html) vermeldt voor de LD2450 expliciet **serieel niveau TTL 3,3 V**, afzonderlijk van PA9 en de 5V-voeding. De pagina specificeert het model, maar noemt daarbij geen afzonderlijke PCB-revisie; V1.1 is op de foto als LD2450 herkenbaar. Dit ondersteunt directe aansluiting van TX en RX op de 3,3V-GPIO's. Een oscilloscoop of level shifter is op basis van deze specificatie niet vereist. Houd beide voedingen uit tijdens het aansluiten en sluit geen 5 V aan op een GPIO. Vermijd actief UART-verkeer naar een uitgeschakeld apparaat; de productspecificatie geeft geen powered-off-tolerantie.

![Voeding](../../data/pictures/20261204_190819.jpg)

Met USB-C rechts en gele DC-bus links toont deze foto links bij de gele bus **+5V en GND**, rechts bij USB **+3.3V en GND**. Het zijn verschillende uitgangen; gebruik voor de radar de 5V-kant. De foto toont geen leesbaar modelnummer: KS0534 is aannemelijk, niet bevestigd. [Keyestudio KS0534](https://docs.keyestudio.com/projects/KS0534/en/latest/docs/KS0534.html) specificeert 500 mA op 5 V, maar pas toepassen op dit exemplaar zodra model/leveranciersinformatie is bevestigd. Meet 5 V en polariteit v??r aansluiting van de radar. De gaatjes op de foto zijn soldeerpunten, geen gegarandeerde insteekbussen; gebruik de corresponderende breadboardrails als de onderzijde geschikte pinnen heeft.
