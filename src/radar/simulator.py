import math


class Simulator:
    """Deterministic cycle: zero, moving, two, three, stationary and lost."""
    def poll(self, now):
        seconds = now / 1000
        phase = int(seconds // 8) % 6
        if phase == 0 or phase == 5:
            return []
        targets = [{'slot': 0, 'x': int(1000 * math.sin(seconds / 3)),
                    'y': 2400, 'speed': 0 if phase == 4 else 20, 'resolution': 320}]
        if phase == 4:
            targets[0]['x'] = 300
        if phase >= 2:
            targets.append({'slot': 1, 'x': -1300, 'y': 3200, 'speed': 0, 'resolution': 320})
        if phase == 3:
            targets.append({'slot': 2, 'x': 1700, 'y': 4100, 'speed': -10, 'resolution': 320})
        return targets
