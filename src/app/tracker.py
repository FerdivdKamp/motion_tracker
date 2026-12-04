import math


def project(x, y, range_mm, radius=135, cx=160, cy=224, fov=60):
    if range_mm <= 0 or y < 0:
        return None
    distance = math.sqrt(x*x + y*y)
    if distance > range_mm or (y == 0 and x != 0):
        return None
    if y and abs(x) > y * math.tan(math.radians(fov)):
        return None
    return (int(cx + x * radius / range_mm), int(cy - y * radius / range_mm))


class Tracker:
    def __init__(self, fade_ms, alpha, ticks_diff):
        self.tracks = {}
        self.fade_ms = fade_ms
        self.alpha = alpha
        self.ticks_diff = ticks_diff

    def update(self, targets, now):
        for target in targets:
            slot = target['slot']
            previous = self.tracks.get(slot)
            item = dict(target)
            if previous is not None:
                item['x'] = previous['x'] + self.alpha * (item['x'] - previous['x'])
                item['y'] = previous['y'] + self.alpha * (item['y'] - previous['y'])
            item['seen'] = now
            self.tracks[slot] = item

    def visible(self, now):
        result = []
        for slot in list(self.tracks):
            item = self.tracks[slot]
            age = self.ticks_diff(now, item['seen'])
            if age > self.fade_ms:
                del self.tracks[slot]
            else:
                result.append((item, max(0, age)))
        return result
