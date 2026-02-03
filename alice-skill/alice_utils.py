from datetime import datetime

def get_time_period():
    hour = datetime.now().hour

    if 6 <= hour < 11:
        return "morning"
    if 11 <= hour < 14:
        return "noon"
    if 14 <= hour < 18:
        return "day"
    if 18 <= hour < 24:
        return "evening"
    return "night"
