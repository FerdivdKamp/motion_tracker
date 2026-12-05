"""Non-blocking tones for sweep hits."""


def frequency_for_distance(distance, max_range, low=1000, high=1500):
    fraction = min(1, max(0, distance / max_range))
    return int(high - fraction * (high - low))


class Buzzer:
    def __init__(self, pwm, ticks_diff, duration_ms, max_range):
        self.pwm = pwm
        self.ticks_diff = ticks_diff
        self.duration_ms = duration_ms
        self.max_range = max_range
        self.started = None
        self.pwm.duty_u16(0)

    def play_hits(self, distances, now):
        if distances:
            self.pwm.freq(frequency_for_distance(min(distances), self.max_range))
            self.pwm.duty_u16(32768)
            self.started = now

    def update(self, now):
        if self.started is not None and self.ticks_diff(now, self.started) >= self.duration_ms:
            self.pwm.duty_u16(0)
            self.started = None
