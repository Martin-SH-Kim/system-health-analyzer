def analyze_usage(percent: float, warning: float, critical: float) -> str:

    if percent >= critical:
        return "CRITICAL"
    elif percent >= warning:
        return "WARNING"
    else:
        return "NORMAL"
