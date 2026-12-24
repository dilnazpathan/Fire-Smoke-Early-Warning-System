
from collections import deque


class TemporalFireSmokeFilter:

    def __init__(self, persistence_frames=3, window_size=5,
                 growth_threshold=1.10):

        self.persistence_frames = persistence_frames
        self.window_size = window_size
        self.growth_threshold = growth_threshold

        self.history = {
            "fire": deque(maxlen=window_size),
            "smoke": deque(maxlen=window_size)
        }

        self.alert_sent = {
            "fire": False,
            "smoke": False
        }

    def update(self, detections):

        alerts = []

        detected_classes = {
            item["class"] for item in detections
        }

        for class_name in ["fire", "smoke"]:

            detected = class_name in detected_classes

            self.history[class_name].append(detected)

            count = sum(self.history[class_name])

            if not detected:
                if count == 0:
                    self.alert_sent[class_name] = False

            if (
                count >= self.persistence_frames
                and not self.alert_sent[class_name]
            ):
                alerts.append(class_name)
                self.alert_sent[class_name] = True

        return alerts
