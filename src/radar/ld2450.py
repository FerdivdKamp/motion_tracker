from radar.parser import Parser


class Radar:
    def __init__(self, uart):
        self.uart = uart
        self.parser = Parser()
        self.io_errors = 0

    def poll(self, now):
        try:
            count = self.uart.any()
            if not count:
                return None
            data = self.uart.read(min(count, 512))
            reports = self.parser.feed(data) if data else []
            return reports[-1] if reports else None
        except OSError as exc:
            self.io_errors += 1
            print('UART error:', exc)
            return None
