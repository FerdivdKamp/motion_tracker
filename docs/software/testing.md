# Testen

Voor de losse toonladdertest op de T-HMI, met aansluiting via het breadboard, zie [passieve buzzer](../hardware/buzzer.md). Deze hardwaretest wordt niet uitgevoerd door de pc-tests hieronder.

Op de pc: `python -m unittest discover -s tests -v`. De fixture `OFFICIAL` komt uit de Hi-Link-handleiding V1.00 sectie 6; de overige frames zijn synthetisch. Tests dekken fragmentatie, meerdere frames, beschadigde framing, lengte, nul tot drie targets, negatieve coordinaten, simulator, verlies en projectie. De protocolparser kan zonder hardware worden uitgevoerd.

Op het bord nog te testen: firmware en `tft_config.py`-compatibiliteit, PSRAM, schermorientatie, font en teken-API, werkelijke verversingssnelheid en geheugengebruik, USB-REPL, UART-ontvangst op 256000 baud, hervatten na stroomuitval en detectie met nul tot drie personen. Het programma zendt geen commando's, dus de verbinding van T-HMI TX naar radar RX is met deze software niet getest. Test die apart in fase 3 met een geldig commando en antwoord.

Controleer dat DEMO zichtbaar is in simulatiemodus, WAIT verschijnt bij losgekoppelde radar, en terugkeer van berichten weer LIVE toont. Test de richting en schaal met bekende posities voor de antenne. Hi-Link vermeldt maximaal 6 m en een horizontale hoek van plus/min 60 graden; praktische detectie hangt af van de omgeving.
