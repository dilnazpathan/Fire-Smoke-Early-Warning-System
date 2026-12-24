def generate_alert(detections):
    if "fire" in detections:
        return "DANGER: Fire detected!"

    elif "smoke" in detections:
        return "WARNING: Smoke detected!"

    else:
        return "SAFE: No fire or smoke detected."