import statistics

def detect_anomaly(values, new_value):

    if len(values) < 5:
        return False, "normal"

    mean = statistics.mean(values)
    std = statistics.stdev(values)

    z_score = abs((new_value - mean) / std) if std else 0

    if z_score > 3:
        return True, "critical"
    elif z_score > 2:
        return True, "warning"

    return False, "normal"